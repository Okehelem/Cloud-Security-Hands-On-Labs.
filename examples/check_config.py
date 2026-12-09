import json
from pathlib import Path
EXPECTED = {"public_access": False, "mfa": True, "encryption": True, "logging": True, "backup": True}
def review(config):
    return [key for key, expected in EXPECTED.items() if config.get(key) is not expected]
if __name__ == "__main__":
    config = json.loads(Path(__file__).with_name("config.json").read_text())
    findings = review(config)
    print("Review findings:", ", ".join(findings) or "none")
    raise SystemExit(bool(findings))
