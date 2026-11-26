import subprocess
import sys
import unittest
from datetime import date, datetime
from pathlib import Path

from indicadores import countdown, date_br, days_since


class DateTests(unittest.TestCase):
    def test_leap_day(self):
        self.assertEqual(date_br("29/02/2024"), date(2024, 2, 29))

    def test_rejects_invalid_and_noncanonical_dates(self):
        for value in ("29/02/2025", "2024-02-29", "1/01/2024", ""):
            with self.subTest(value=value), self.assertRaises(ValueError):
                date_br(value)

    def test_same_day_is_zero(self):
        today = date(2025, 1, 1)
        self.assertEqual(days_since(today, today), 0)

    def test_day_difference_across_year_boundary(self):
        self.assertEqual(days_since(date(2024, 12, 31), date(2025, 1, 1)), 1)

    def test_missing_is_distinct_from_zero(self):
        self.assertIsNone(days_since(None, date(2025, 1, 1)))

    def test_future_reference_rejected(self):
        with self.assertRaises(ValueError):
            days_since(date(2025, 1, 2), date(2025, 1, 1))


class CountdownTests(unittest.TestCase):
    def test_days_hours_minutes(self):
        self.assertEqual(
            countdown(datetime.fromisoformat("2026-11-28T12:30:00-03:00"),
                      datetime.fromisoformat("2026-11-26T09:00:00-03:00")),
            {"days": 2, "hours": 3, "minutes": 30},
        )

    def test_expired_or_equal_is_zero(self):
        now = datetime.fromisoformat("2026-11-26T09:00:00-03:00")
        for target in (now, datetime.fromisoformat("2026-11-25T12:00:00-03:00")):
            with self.subTest(target=target):
                self.assertEqual(countdown(target, now), {"days": 0, "hours": 0, "minutes": 0})

    def test_equivalent_time_zones_produce_zero(self):
        self.assertEqual(
            countdown(datetime.fromisoformat("2026-11-26T09:00:00-03:00"),
                      datetime.fromisoformat("2026-11-26T12:00:00+00:00")),
            {"days": 0, "hours": 0, "minutes": 0},
        )

    def test_rejects_missing_timezone(self):
        with self.assertRaises(ValueError):
            countdown(datetime(2026, 11, 27), datetime(2026, 11, 26))


class CliTests(unittest.TestCase):
    @staticmethod
    def run_cli(*args):
        return subprocess.run(
            [sys.executable, str(Path(__file__).with_name("indicadores.py")), *args],
            capture_output=True, text=True, check=False,
        )

    def test_days_command_outputs_json(self):
        result = self.run_cli("dias", "--hoje", "26/11/2026", "--producao", "23/11/2026")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.strip(), '{"producao": 3, "distribuicao": null}')

    def test_countdown_command_outputs_json(self):
        result = self.run_cli("contagem", "--agora", "2026-11-26T09:00:00-03:00",
                              "--alvo", "2026-11-28T12:30:00-03:00")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.strip(), '{"days": 2, "hours": 3, "minutes": 30}')

    def test_invalid_input_with_no_json_output(self):
        result = self.run_cli("dias", "--hoje", "26/11/2026", "--producao", "27/11/2026")
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")


if __name__ == "__main__":
    unittest.main()
