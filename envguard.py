"""Compare environment variable names without ever displaying their values."""
import argparse
import json
import re
import sys
from pathlib import Path

KEY_PATTERN = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")


def parse_keys(text: str) -> set[str]:
    keys: set[str] = set()
    for line_number, raw_line in enumerate(text.splitlines(), start=1):
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("export "):
            line = line[7:].lstrip()
        key, separator, _value = line.partition("=")
        if not separator:
            continue
        key = key.strip()
        if not KEY_PATTERN.fullmatch(key):
            raise ValueError(f"Invalid variable name on line {line_number}")
        keys.add(key)
    return keys


def compare(env_text: str, example_text: str) -> dict[str, list[str]]:
    actual = parse_keys(env_text)
    expected = parse_keys(example_text)
    return {
        "missing": sorted(expected - actual),
        "unused": sorted(actual - expected),
        "matched": sorted(actual & expected),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Compare .env variable names safely")
    parser.add_argument("--env", default=".env", help="Path to actual environment file")
    parser.add_argument("--example", default=".env.example", help="Template file")
    parser.add_argument("--json", action="store_true", help="Print JSON output")
    parser.add_argument("--strict", action="store_true", help="Exit with code 1 on missing or unused keys")
    args = parser.parse_args()
    try:
        result = compare(
            Path(args.env).read_text(encoding="utf-8"),
            Path(args.example).read_text(encoding="utf-8"),
        )
    except (OSError, ValueError) as exc:
        print(f"envguard: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        for label in ("missing", "unused", "matched"):
            print(f"{label.title()}:")
            for key in result[label]:
                print(f"  {key}")
            if not result[label]:
                print("  (none)")
    has_drift = bool(result["missing"] or result["unused"])
    return 1 if args.strict and has_drift else 0


if __name__ == "__main__":
    raise SystemExit(main())
