# Security Labs

A collection of small, reproducible cybersecurity demonstrations with an emphasis on defensive analysis and safe local testing.

## Featured Lab: Authentication Log Analyzer

`src/analyze_logs.py` reads newline-delimited JSON authentication logs and reports repeated failed login attempts by source IP.

### Run

```bash
python3 src/analyze_logs.py samples/auth.log --threshold 3
python3 -m unittest discover -s tests -v
```

### Input format

```json
{"timestamp":"2026-12-27T22:40:00Z","ip":"203.0.113.10","event":"login_failed","user":"demo"}
```

## Ethics

Use these labs only on systems you own or are authorized to test.
