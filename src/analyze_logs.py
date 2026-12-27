#!/usr/bin/env python3
"""Summarize repeated failed authentication attempts in JSON Lines logs."""

import argparse
import json
from collections import Counter
from pathlib import Path


def find_failed_logins(log_path: Path, threshold: int = 3) -> dict[str, int]:
    failures: Counter[str] = Counter()

    with log_path.open("r", encoding="utf-8") as log_file:
        for line_number, line in enumerate(log_file, start=1):
            if not line.strip():
                continue
            try:
                event = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f"Invalid JSON on line {line_number}") from exc

            if event.get("event") == "login_failed":
                ip = event.get("ip")
                if isinstance(ip, str) and ip:
                    failures[ip] += 1

    return {ip: count for ip, count in failures.items() if count >= threshold}


def main() -> None:
    parser = argparse.ArgumentParser(description="Detect repeated failed authentication attempts")
    parser.add_argument("log", type=Path, help="Newline-delimited JSON log file")
    parser.add_argument("--threshold", type=int, default=3, help="Minimum failures to report")
    args = parser.parse_args()

    if args.threshold < 1:
        parser.error("--threshold must be at least 1")

    findings = find_failed_logins(args.log, args.threshold)
    if not findings:
        print("No repeated failed login activity detected.")
        return

    print("Repeated failed login activity:")
    for ip, count in sorted(findings.items(), key=lambda item: (-item[1], item[0])):
        print(f"{ip}: {count} failures")


if __name__ == "__main__":
    main()
