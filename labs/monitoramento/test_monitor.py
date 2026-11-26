import json
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from monitor import Monitor, Signal


class MonitorTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        self.monitor = Monitor(self.db)

    def emit(self, minute, state, device="demo-01"):
        reachable, playing = {"offline": (False, False), "reproducao": (True, False),
                              "normal": (True, True)}[state]
        return self.monitor.apply(Signal(device, f"2026-01-01T12:{minute:02}:00+00:00",
                                         reachable, playing))

    def test_single_failure_does_not_open(self):
        self.assertEqual(self.emit(0, "offline"), "observacao")
        self.assertEqual(self.monitor.report(), [])

    def test_two_consecutive_failures_open(self):
        self.emit(0, "offline")
        self.assertEqual(self.emit(1, "offline"), "aberto")
        self.assertEqual(self.monitor.report()[0]["category"], "offline")

    def test_categories_have_separate_confirmation(self):
        self.emit(0, "offline")
        self.assertEqual(self.emit(1, "reproducao"), "observacao")
        self.assertEqual(self.emit(2, "reproducao"), "aberto")

    def test_duplicate_does_not_count_twice(self):
        self.emit(0, "offline")
        self.assertEqual(self.emit(0, "offline"), "duplicado")
        self.assertEqual(self.monitor.report(), [])

    def test_timezones_identify_same_signal(self):
        self.emit(0, "normal")
        other = Signal("demo-01", "2026-01-01T09:00:00-03:00", True, True)
        self.assertEqual(self.monitor.apply(other), "duplicado")

    def test_conflict_and_late_signal_rejected(self):
        self.emit(1, "offline")
        with self.assertRaisesRegex(ValueError, "conflitantes"):
            self.emit(1, "normal")
        with self.assertRaisesRegex(ValueError, "fora de ordem"):
            self.emit(0, "normal")
        self.assertEqual(self.emit(2, "offline"), "aberto")

    def test_state_changes_update_without_new_incident(self):
        self.emit(0, "offline")
        self.emit(1, "offline")
        self.assertEqual(self.emit(2, "reproducao"), "atualizado")
        self.assertEqual([x["category"] for x in self.monitor.report()], ["reproducao"])

    def test_recovers_and_can_open_a_new_incident(self):
        self.emit(0, "offline")
        self.emit(1, "offline")
        self.assertEqual(self.emit(2, "normal"), "recuperado")
        self.emit(3, "offline")
        self.emit(4, "offline")
        first, second = self.monitor.report()
        self.assertIsNotNone(first["closed_at"])
        self.assertIsNone(second["closed_at"])

    def test_devices_are_independent(self):
        self.emit(0, "offline", "a")
        self.emit(1, "offline", "b")
        self.assertEqual(self.monitor.report(), [])

    def test_rejects_invalid_input(self):
        for event in (Signal("", "2026-01-01T12:00:00+00:00", True, True),
                      Signal("demo", "2026-01-01T12:00:00", True, True),
                      Signal("demo", "2026-01-01T12:00:00+00:00", False, True)):
            with self.subTest(event=event), self.assertRaises(ValueError):
                self.monitor.apply(event)

    def test_cli_replay_preserves_incident_history(self):
        here = Path(__file__).parent
        with tempfile.TemporaryDirectory() as tmp:
            command = [sys.executable, str(here / "monitor.py"), "--db",
                       str(Path(tmp) / "observacoes.sqlite"), str(here / "sinais.jsonl")]
            first = subprocess.check_output(command, text=True)
            second = subprocess.check_output(command, text=True)
            self.assertEqual(first, second)
            incidents = json.loads(second)
            self.assertEqual(len(incidents), 2)
            self.assertIsNotNone(incidents[0]["closed_at"])
            self.assertIsNone(incidents[1]["closed_at"])


if __name__ == "__main__":
    unittest.main()
