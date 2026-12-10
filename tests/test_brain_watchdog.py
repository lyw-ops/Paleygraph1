import unittest
from datetime import datetime, timezone

from scripts.brain_watchdog import evaluate


class DispatchGateTest(unittest.TestCase):
    def setUp(self):
        self.now = datetime.now(timezone.utc)
        stamp = self.now.isoformat()
        self.session = {"id": "brain", "project": "Paley", "role": "root", "tool": "codex",
                        "lastActivity": stamp, "pct": 49.9}
        self.sessions = {"updatedAt": stamp, "sessions": [self.session]}
        self.codex = {"sampledAt": stamp, "primaryWindowMin": 300, "primaryPct": 99,
                      "secondaryWindowMin": 10080, "secondaryPct": 5}
        self.claude = {"sampledAt": stamp, "fiveHourPct": 4, "weeklyPct": 40}
        self.summary = {"updatedAt": stamp, "quota": {"codex": self.codex, "claude": self.claude}}
        self.config = {"thresholds": {"rootPct": 50},
                       "quotaAlerts": {"codexWeeklyPct": 90, "claudeWeeklyPct": 80, "claude5hPct": 90}}

    def check(self, provider, session="brain"):
        return evaluate(provider, session, {"tool": "codex", "currentRootSessionId": "brain"},
                        self.config, self.sessions, self.summary, self.now)["allow"]

    def test_rotation_and_account_boundaries(self):
        self.assertTrue(self.check("claude"))
        self.claude["fiveHourPct"] = 90
        self.assertFalse(self.check("claude"))
        self.assertTrue(self.check("codex"))
        self.codex["secondaryPct"] = 90
        self.assertFalse(self.check("codex"))
        self.codex["secondaryPct"] = 1
        self.session["pct"] = 50
        self.assertFalse(self.check("codex"))

    def test_user_hold_blocks_dispatch_whatever_the_quota(self):
        state = {"tool": "codex", "currentRootSessionId": "brain"}
        result = evaluate("codex", "brain", state, self.config, self.sessions, self.summary, self.now,
                          user_hold=True)
        self.assertFalse(result["allow"])
        self.assertTrue(any("user hold" in reason for reason in result["limits_reached"]))
        self.assertTrue(evaluate("codex", "brain", state, self.config, self.sessions, self.summary, self.now,
                                 user_hold=False)["allow"])

    def test_missing_stale_and_wrong_chat(self):
        with self.assertRaises(ValueError):
            self.check("claude", "worker")
        self.claude["sampledAt"] = "2000-01-01T00:00:00Z"
        with self.assertRaises(ValueError):
            self.check("claude")
        self.assertTrue(self.check("codex"))
        self.codex["secondaryWindowMin"] = None
        with self.assertRaises(ValueError):
            self.check("codex")

    def test_named_dispatcher_only_for_granted_rounds(self):
        state = {"tool": "codex", "currentRootSessionId": "brain"}
        self.sessions["sessions"].append({**self.session, "id": "named", "role": "leaf"})
        hold = {"authorization": {"rounds": [312, 313, 314], "dispatcher_session_id": "named"}}

        def check(session, round_number):
            return evaluate("codex", session, state, self.config, self.sessions, self.summary,
                            self.now, user_hold=hold, dispatch_round=round_number)["allow"]

        self.assertTrue(check("named", 312))
        self.assertFalse(check("brain", 312))
        with self.assertRaises(ValueError):
            check("named", 315)
        self.codex["secondaryPct"] = 90
        self.assertFalse(check("named", 312))

    def test_only_the_appointed_brain_passes(self):
        state = {"tool": "codex", "currentRootSessionId": "brain"}

        def allow(appointment):
            return evaluate("codex", "brain", state, self.config, self.sessions, self.summary, self.now,
                            appointment=appointment)

        self.assertTrue(allow({"brain": {"tool": "codex", "session_id": "brain"}})["allow"])
        for other in ({"brain": {"tool": "claude", "session_id": "brain"}},
                      {"brain": {"tool": "codex", "session_id": "successor"}}, {}):
            result = allow(other)
            self.assertFalse(result["allow"])
            self.assertIn("not the appointed brain (coordination/brain/appointment.json)", result["limits_reached"])
