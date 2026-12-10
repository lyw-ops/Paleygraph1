"""Gate new Paley assignments using MacOps and the registered or named dispatcher."""

import argparse
import json
import math
import os
import sys
from datetime import datetime, timezone
from pathlib import Path


def read(path):
    return json.loads(path.read_text())


def fresh(stamp, minutes, now, label):
    sampled = datetime.fromisoformat(stamp.replace("Z", "+00:00"))
    if sampled.tzinfo is None or not 0 <= (now - sampled).total_seconds() <= 60 * minutes:
        raise ValueError(f"{label}: sample outside the {minutes}-minute window")


def percent(value, label):
    if type(value) not in (int, float) or not math.isfinite(value) or not 0 <= value <= 100:
        raise ValueError(f"{label}: missing or invalid percentage")
    return value


USER_HOLD = Path(__file__).resolve().parents[1] / "coordination" / "user-hold.json"
APPOINTMENT = Path(__file__).resolve().parents[1] / "coordination" / "brain" / "appointment.json"


def named_dispatch_authorized(hold, session_id, dispatch_round):
    grant = hold.get("authorization") if isinstance(hold, dict) else None
    if not session_id or type(dispatch_round) is not int or not isinstance(grant, dict):
        return False
    rounds = grant.get("rounds")
    return (grant.get("dispatcher_session_id") == session_id and isinstance(rounds, list)
            and all(type(number) is int for number in rounds) and dispatch_round in rounds)


def evaluate(provider, session_id, state, config, sessions, summary, now,
             rotation_signal=None, user_hold=False, dispatch_round=None, appointment=None):
    scoped = named_dispatch_authorized(user_hold, session_id, dispatch_round)
    if not scoped and (state["tool"] != "codex" or session_id != state["currentRootSessionId"]):
        raise ValueError("this chat is not the registered Paley coordinator")
    fresh(sessions["updatedAt"], 10, now, "sessions")
    fresh(summary["updatedAt"], 10, now, "summary")
    root = next((s for s in sessions["sessions"] if s["id"] == session_id
                 and s["tool"] == "codex" and s["project"] == "Paley"
                 and (scoped or s["role"] == "root")), None)
    if root is None:
        raise ValueError("registered Paley coordinator missing from session sample")
    fresh(root["lastActivity"], 10, now, "coordinator")
    alerts = config["quotaAlerts"]
    thresholds = config["thresholds"]
    checks = [("root context", root.get("pct"), thresholds["rootPct"])]
    codex = summary["quota"]["codex"]
    fresh(codex["sampledAt"], 30, now, "Codex quota")
    weekly = next((codex.get(k + "Pct") for k in ("primary", "secondary")
                   if codex.get(k + "WindowMin") == 10080), None)
    checks.append(("Codex weekly", weekly, alerts["codexWeeklyPct"]))
    if provider == "claude":
        claude = summary["quota"]["claude"]
        fresh(claude["sampledAt"], 120, now, "Claude quota")
        checks.extend([("Claude five-hour", claude.get("fiveHourPct"), alerts["claude5hPct"]),
                       ("Claude weekly", claude.get("weeklyPct"), alerts["claudeWeeklyPct"])])
    readings = {k: percent(v, k) for k, v, limit in checks}
    reached = [k for k, v, limit in checks if readings[k] >= percent(limit, k + " limit")]
    if state.get("handoffReadyFor") == session_id:
        reached.append("coordinator handoff recorded")
    if (not scoped and state.get("pendingRotation")) or rotation_signal == session_id:
        reached.append("automatic coordinator rotation")
    if user_hold is not False and not scoped:
        reached.append("user hold on new assignments (coordination/user-hold.json)")
    if appointment is not None:
        brain = appointment.get("brain") if isinstance(appointment, dict) else None
        if not isinstance(brain, dict) or (brain.get("tool"), brain.get("session_id")) != ("codex", session_id):
            reached.append("not the appointed brain (coordination/brain/appointment.json)")
    return {"allow": not reached, "used_percent": readings, "limits_reached": reached}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("provider", choices=("codex", "claude"))
    parser.add_argument("--dispatch-round", type=int, help="round for a named user authorization")
    parser.add_argument("--run", nargs=argparse.REMAINDER, help="execute this assignment command only when allowed")
    args = parser.parse_args()
    home = Path.home() / ".local/share/macops"
    try:
        config = read(home / "config/watchdog.json")
        project = next(p for p in config["projects"] if p["name"] == "Paley")
        signal = home / "state/paley-rotation-due.json"
        latched_root = read(signal)["root"] if signal.exists() else None
        hold = read(USER_HOLD) if USER_HOLD.exists() else None
        session_id = os.environ.get("CODEX_THREAD_ID")
        if named_dispatch_authorized(hold, session_id, args.dispatch_round):
            import research_index

            next_round = research_index.latest_record(research_index.records()).round_number + 1
            if args.dispatch_round != next_round:
                raise ValueError(f"the named authorization applies to the next round (R{next_round}) only")
        result = evaluate(args.provider, session_id,
                          read(Path(project["stateFile"])), config,
                          read(home / "state/sessions.json"), read(home / "state/summary.json"),
                          datetime.now(timezone.utc), latched_root,
                          hold if isinstance(hold, dict) else USER_HOLD.exists(), args.dispatch_round,
                          read(APPOINTMENT) if APPOINTMENT.exists() else None)
    except (OSError, KeyError, TypeError, ValueError, AttributeError, StopIteration) as error:
        result = {"allow": False, "reason": f"unavailable telemetry or registration: {error}"}
        if USER_HOLD.exists():
            result["limits_reached"] = ["user hold on new assignments (coordination/user-hold.json)"]
    print(json.dumps(result), flush=True)
    if not result["allow"]:
        return 2
    if args.run:
        os.execvp(args.run[0], args.run)
    return 0


if __name__ == "__main__":
    sys.exit(main())
