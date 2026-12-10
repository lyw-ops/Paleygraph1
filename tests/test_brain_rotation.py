import json
import os
import subprocess
import sys
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path
from uuid import uuid4


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "brain_rotation.py"


class BrainRotationTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name).resolve()
        self.root_id = str(uuid4())
        self.record = self.home / "root.json"
        self.snapshots = self.home / ".local/share/macops/state"
        self.snapshots.mkdir(parents=True)
        config = self.snapshots.parent / "config"
        config.mkdir()
        (config / "watchdog.json").write_text(json.dumps({
            "thresholds": {"rootPct": 50},
            "projects": [{"name": "Paley", "stateFile": str(self.record)}]}))
        self.record.write_text(json.dumps({
            "tool": "codex", "currentRootSessionId": self.root_id,
            "projectDir": str(self.home), "activeWorkers": ["in-flight"]}))
        self.sample(49.9)

    def sample(self, pct):
        (self.snapshots / "sessions.json").write_text(json.dumps({
            "updatedAt": datetime.now(timezone.utc).isoformat(),
            "sessions": [{"id": self.root_id, "pct": pct, "tool": "codex", "project": "Paley"}]}))

    def command(self, *args, session=None, check=True):
        result = subprocess.run([sys.executable, "-B", str(SCRIPT), *args], cwd=self.home,
                                env={**os.environ, "HOME": str(self.home), "CODEX_THREAD_ID": session or self.root_id},
                                capture_output=True, text=True, check=check)
        return json.loads(result.stdout) if check else result.returncode

    def test_two_watchers_and_lost_creation_reply(self):
        self.assertEqual(self.command("reserve")["action"], "idle")
        self.sample(50)
        with ThreadPoolExecutor(max_workers=2) as pool:
            results = list(pool.map(lambda _: self.command("reserve"), range(2)))
        self.assertEqual({x["action"] for x in results}, {"wait", "create"})
        self.assertEqual(results[0]["ticket"], results[1]["ticket"])
        ticket = results[0]["ticket"]
        state = json.loads(self.record.read_text())
        state["pendingRotation"]["reservedAt"] = (datetime.now(timezone.utc) - timedelta(minutes=11)).isoformat()
        self.record.write_text(json.dumps(state))
        retry = self.command("reserve")
        self.assertEqual((retry["action"], retry["ticket"]), ("reconcile", ticket))
        successor = str(uuid4())
        self.command("receipt", ticket, successor)
        self.assertNotEqual(self.command("claim", ticket, session=str(uuid4()), check=False), 0)
        self.command("claim", ticket, session=successor)
        self.assertEqual(self.command("receipt", ticket, successor)["action"], "registered")
        self.assertEqual(self.command("claim", ticket, session=successor)["root"], successor)
        self.assertNotEqual(self.command("claim", ticket, session=self.root_id, check=False), 0)
        state = json.loads(self.record.read_text())
        self.assertEqual(state["generation"], 2)
        self.assertEqual(state["activeWorkers"], ["in-flight"])
        self.assertEqual(self.command("reserve")["action"], "idle")

    def test_claim_carries_the_appointment(self):
        brain = self.home / "coordination" / "brain" / "appointment.json"
        brain.parent.mkdir(parents=True)
        brain.write_text(json.dumps({"brain": {"tool": "codex", "session_id": self.root_id, "generation": 1},
            "user_appointment": {"user_words": "Use this chat.", "said_at": "2026-12-10", "source": "chat"}}))
        hold = self.home / "coordination" / "user-hold.json"
        hold.write_text(json.dumps({"user_words": "pause", "authorization": {
            "rounds": [9], "dispatcher_session_id": self.root_id, "through_rotation": True}}))
        self.sample(50)
        ticket = self.command("reserve")["ticket"]
        successor = str(uuid4())
        self.command("receipt", ticket, successor)
        result = self.command("claim", ticket, session=successor)
        self.assertIn("moved with it", result["appointment"])
        data = json.loads(brain.read_text())
        self.assertEqual((data["brain"]["session_id"], data["brain"]["generation"]), (successor, 2))
        self.assertEqual(data["history"][0]["session_id"], self.root_id)
        self.assertEqual(json.loads(hold.read_text())["authorization"]["dispatcher_session_id"], successor)
        self.assertNotIn("appointment", self.command("claim", ticket, session=successor))

    def test_compaction_after_macops_sample(self):
        signal = self.snapshots / "paley-rotation-due.json"
        signal.write_text(json.dumps({"root": str(uuid4())}))
        self.assertEqual(self.command("reserve")["action"], "idle")
        signal.write_text(json.dumps({"root": self.root_id}))
        self.assertEqual(self.command("reserve")["action"], "create")
