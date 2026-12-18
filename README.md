# QuietPulse

Minimalist uptime & incident triage agent built to cut alert spam.

## Files
- `probe.py` — checks URL health and latency
- `triage.py` — marks `OK`, `SLOW`, or `DOWN`
- `state.py` — local JSON state for quick testing
- `runner.py` — CLI runner
- `state_ddb.py` — DynamoDB state (avoids repeat alerts across runs)
- `lambda_handler.py` — AWS Lambda entry point
- `index.html` — simple status view

## Run locally
python3 runner.py
