# Local configuration review
New synthetic demonstration; not an AWS or Azure scanner. Python 3 only. Run `python examples/check_config.py` from the repository root. Expected findings: public_access, logging; exit 1. Set public_access to false and logging to true to obtain exit 0. Missing or non-boolean values fail checks. Never use this as proof of production compliance.
