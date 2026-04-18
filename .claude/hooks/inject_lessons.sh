#!/usr/bin/env bash
# UserPromptSubmit / SessionStart hook — inject lessons.md context.
#
# Usage: inject_lessons.sh [full|titles]
#   - full   : emit last 3 entries with full body (SessionStart default).
#   - titles : emit last 3 entries as date + title line only (UserPromptSubmit).
#   - (unset or unknown) : fall back to `full` (safe default).
#
# Env override for tests:
#   - RESEARCH_HUB_ROOT : absolute path that replaces the auto-computed ROOT.
#
# Stdout is appended to the user prompt context.
set -euo pipefail

MODE="${1:-full}"
if [[ "$MODE" != "full" && "$MODE" != "titles" ]]; then
  echo "inject_lessons.sh: unknown mode '$MODE', defaulting to full" >&2
  MODE="full"
fi

if [[ -n "${RESEARCH_HUB_ROOT:-}" ]]; then
  ROOT="$RESEARCH_HUB_ROOT"
else
  ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
fi
GLOBAL="$ROOT/docs/lessons.md"

echo "<research-hub-lessons>"

if [[ -f "$GLOBAL" ]]; then
  python3 - "$GLOBAL" <<'PY'
import re, sys
path = sys.argv[1]
try:
    txt = open(path, encoding="utf-8").read()
except Exception:
    print("lessons.md: unreadable")
    sys.exit(0)

# Entries are ## YYYY-MM-DD headings. Split on them and keep the last 3.
parts = re.split(r"(?m)^## (\d{4}-\d{2}-\d{2}[^\n]*)$", txt)
# parts = [preamble, date1, body1, date2, body2, ...]
pairs = []
for i in range(1, len(parts), 2):
    date = parts[i].strip()
    body = parts[i + 1] if i + 1 < len(parts) else ""
    pairs.append((date, body.rstrip()))

if not pairs:
    print("global: (no dated entries)")
    sys.exit(0)

recent = pairs[-3:]
print(f"global: {len(pairs)} entries total, showing last {len(recent)}")
for date, body in recent:
    print(f"## {date}")
    # Trim each body to ~20 lines to stay lightweight.
    lines = [ln for ln in body.splitlines() if ln.strip()]
    if len(lines) > 20:
        lines = lines[:20] + ["...(truncated)"]
    for ln in lines:
        print(ln)
    print()
PY
else
  echo "global: (docs/lessons.md missing)"
fi

# Domain counts only.
for name in lessons-paper lessons-research lessons-impl lessons-analysis; do
  f="$ROOT/docs/${name}.md"
  if [[ -f "$f" ]]; then
    count=$(awk '/^## [0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]/ {c++} END{print c+0}' "$f")
    printf "%s: %s entries (Read the file in-session when working in this domain)\n" "$name" "$count"
  fi
done

echo "</research-hub-lessons>"
