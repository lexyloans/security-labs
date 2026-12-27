import json
import tempfile
import unittest
from pathlib import Path

from src.analyze_logs import find_failed_logins


class FailedLoginTests(unittest.TestCase):
    def test_flags_ip_at_threshold(self) -> None:
        events = [
            {"event": "login_failed", "ip": "203.0.113.10"},
            {"event": "login_failed", "ip": "203.0.113.10"},
            {"event": "login_failed", "ip": "203.0.113.10"},
            {"event": "login_failed", "ip": "198.51.100.20"},
            {"event": "login_success", "ip": "203.0.113.10"},
        ]

        with tempfile.TemporaryDirectory() as directory:
            log_path = Path(directory) / "auth.log"
            log_path.write_text("\n".join(json.dumps(event) for event in events), encoding="utf-8")
            findings = find_failed_logins(log_path, threshold=3)

        self.assertEqual(findings, {"203.0.113.10": 3})


if __name__ == "__main__":
    unittest.main()
