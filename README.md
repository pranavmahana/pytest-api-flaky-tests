# Pytest API Tests and Flaky Test Detector

A small pytest suite that exercises a local users API and detects tests that
have both passed and failed across multiple runs. The API is served by a
test fixture, so the suite does not need an external service.

## Run the tests

```bash
python -m pip install -r python_tests/requirements.txt
python -m pytest -v python_tests
```

## What's included

- `python_tests/test_users_api.py` — user creation, retrieval, name-length
  boundaries, and unknown-user behavior.
- `python_tests/test_flaky.py` — cases for the flaky-test detector.
- `python_tests/flaky.py` — returns test names observed with both passing and
  failing results.
- `.github/workflows/python-tests.yml` — runs the suite on pushes, pull
  requests, and manual dispatches.
