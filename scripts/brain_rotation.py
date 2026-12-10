"""Reserve one desktop-chat handoff per Paley coordinator, then register its successor."""

import argparse
import fcntl
import json
import os
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path
from uuid import UUID, uuid4

from brain_watchdog import fresh, percent, read


def write_state(path, state):
    with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, delete=False) as stream:
        temp = Path(stream.name)
        try:
            json.dump(state, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        except BaseException:
            temp.unlink(missing_ok=True)
            raise
    try:
        os.replace(temp, path)
    finally:
        temp.unlink(missing_ok=True)


def reserve(state, due, now):
    pending = state.get("pendingRotation")
    if pending:
        if pending["from"] != state["currentRootSessionId"]:
            raise ValueError("reservation belongs to another coordinator")
        retry_at = datetime.fromisoformat(pending["reservedAt"]) + timedelta(minutes=10)
        if now < retry_at:
            return {"action": "wait", **pending}
        pending["reservedAt"] = now.isoformat()
        return {"action": "reconcile", **pending}
    if not due:
        return {"action": "idle"}
    ticket = str(uuid4())
    pending = {"from": state["currentRootSessionId"], "ticket": ticket,
               "title": f"Paley coordinator {state.get('generation', 1) + 1} · {ticket[:8]}",
               "reservedAt": now.isoformat()}
    state["pendingRotation"] = pending
    return {"action": "create", **pending}


def receipt(state, ticket, session):
    if not session or str(UUID(session)) != session:
        raise ValueError("invalid desktop chat ID")
    if state.get("lastRotationTicket") == ticket and state["currentRootSessionId"] == session:
        return {"action": "registered", "root": session}
    pending = state.get("pendingRotation") or {}
    if pending.get("ticket") != ticket or pending.get("from") != state["currentRootSessionId"]:
        raise ValueError("unmatched desktop receipt")
    if pending.get("successor", session) != session or session == pending["from"]:
        raise ValueError("another chat already owns the receipt")
    pending["successor"] = session
    return {"action": "delivered", "successor": session}


def claim(state, ticket, session, now):
    if not session or str(UUID(session)) != session:
        raise ValueError("missing or invalid Codex chat ID")
    if state.get("lastRotationTicket") == ticket and state["currentRootSessionId"] == session:
        return {"action": "registered", "root": session}
    pending = state.get("pendingRotation") or {}
    if pending.get("ticket") != ticket or pending.get("from") != state["currentRootSessionId"]:
        raise ValueError("stale or unknown rotation ticket")
    if pending.get("successor", session) != session:
        raise ValueError("this chat does not own the desktop receipt")
    if session == pending["from"]:
        raise ValueError("successor must be a fresh chat")
    state.update(previousRootSessionId=pending["from"], currentRootSessionId=session,
                 lastRotationTicket=ticket, since=now.isoformat(), generation=state.get("generation", 1) + 1)
    state.pop("pendingRotation")
    for key in ("handoffReadyFor", "handoffReadyAt", "handoffReason"):
        state.pop(key, None)
    return {"action": "registered", "root": session}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("reserve", "claim", "receipt"))
    parser.add_argument("ticket", nargs="?")
    parser.add_argument("successor", nargs="?")
    args = parser.parse_args()
    base = Path.home() / ".local/share/macops"
    cfg = read(base / "config/watchdog.json")
    project = next(p for p in cfg["projects"] if p["name"] == "Paley")
    path = Path(project["stateFile"])
    now = datetime.now(timezone.utc)
    with path.with_suffix(".lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        state = read(path)
        original = json.dumps(state)
        if args.action == "claim":
            if Path.cwd().resolve() != Path(state["projectDir"]).resolve():
                raise ValueError("claim must run in the Paley project")
            predecessor = (state.get("pendingRotation") or {}).get("from")
            result = claim(state, args.ticket, os.getenv("CODEX_THREAD_ID"), now)
            if predecessor and result.get("root") != predecessor and "pendingRotation" not in state:
                from brain_control import carry_rotation

                note = carry_rotation(Path(state["projectDir"]), "codex", predecessor, result["root"],
                                      state.get("generation"))
                if note:
                    result["appointment"] = note
        elif args.action == "receipt":
            result = receipt(state, args.ticket, args.successor)
        else:
            root = state["currentRootSessionId"]
            signal = base / "state/paley-rotation-due.json"
            due = state.get("handoffReadyFor") == root or (signal.exists() and read(signal)["root"] == root)
            if not due and not state.get("pendingRotation"):
                snapshot = read(base / "state/sessions.json")
                fresh(snapshot["updatedAt"], 10, now, "sessions")
                entry = next((s for s in snapshot["sessions"] if s["id"] == root
                              and s["tool"] == "codex" and s["project"] == "Paley"), None)
                due = bool(entry and entry.get("pct") is not None and
                           percent(entry["pct"], "context") >= cfg["thresholds"]["rootPct"])
            result = reserve(state, due, now)
        if original != json.dumps(state):
            write_state(path, state)
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
