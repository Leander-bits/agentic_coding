"""Generate the Copilot copy after editing AGENTS.md. Use --check for a read-only check."""

import argparse
import difflib
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "AGENTS.md"
TARGET = ROOT / ".github" / "copilot-instructions.md"
HEADER = (
    "<!-- Generated from AGENTS.md. Edit the source file instead. -->\n"
    "<!-- All paths below are relative to the repo root. -->\n\n"
)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check that the files match and fail if they differ.")
    args = parser.parse_args()

    source = SOURCE.read_text(encoding="utf-8")
    if not source.strip():
        print("Error: AGENTS.md is empty.", file=sys.stderr)
        return 1
    expected = HEADER + source.rstrip() + "\n"

    if args.check:
        actual = TARGET.read_text(encoding="utf-8") if TARGET.exists() else ""
        if actual != expected:
            print("Error: The Copilot copy does not match AGENTS.md.", file=sys.stderr)
            print("To regenerate the copy, run: python scripts/sync_instructions.py", file=sys.stderr)
            sys.stdout.writelines(
                difflib.unified_diff(
                    actual.splitlines(keepends=True),
                    expected.splitlines(keepends=True),
                    fromfile=".github/copilot-instructions.md (current)",
                    tofile=".github/copilot-instructions.md (expected)",
                )
            )
            return 1
        print("Pass: Codex and Copilot core rules match.")
        return 0

    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(expected, encoding="utf-8", newline="\n")
    print("Updated .github/copilot-instructions.md from AGENTS.md.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
