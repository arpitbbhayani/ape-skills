#!/usr/bin/env bash
# Validates an audit report against reference/report-template.md.
# Usage: ./evals/check-report.sh path/to/report.md

set -euo pipefail

if [[ $# -ne 1 ]]; then
  echo "Usage: $0 <report.md>" >&2
  exit 2
fi

REPORT="$1"
if [[ ! -f "$REPORT" ]]; then
  echo "FAIL: file not found: $REPORT" >&2
  exit 1
fi

errors=0
fail() {
  echo "FAIL: $1"
  errors=$((errors + 1))
}

# 1. Required top-level title
if ! grep -qE '^# Audit: .+' "$REPORT"; then
  fail "Missing '# Audit: <paper title>' heading"
fi

# 2. Required sections in exact order (## Artifact findings is optional)
required_headings=(
  "## Verdict"
  "## Why it could be accepted"
  "## Why it could be rejected"
  "## Scores"
  "## Predicted reviews"
  "## Venue rules"
  "## Novelty and positioning"
  "## Evaluation findings"
  "## What would change the verdict"
  "## Venue fit"
  "## Not verified"
)

last_line=0
for heading in "${required_headings[@]}"; do
  line=$(grep -n -F -x "$heading" "$REPORT" | head -n 1 | cut -d: -f1 || true)
  if [[ -z "$line" ]]; then
    fail "Missing required heading: $heading"
  elif (( line <= last_line )); then
    fail "Heading out of order: $heading (line $line after line $last_line)"
  else
    last_line=$line
  fi
done

# 3. Verdict line format
if ! grep -qE '^\*\*(Desk-reject risk( \(underlying merit: (Likely reject|Borderline: revision likely|Likely accept)\))?|Likely reject|Borderline: revision likely|Likely accept)\*\* · confidence (high|medium|low)$' "$REPORT"; then
  fail "Verdict line does not match template format (**<Verdict>** · confidence <high|medium|low>)"
fi

# 4. Six scored criteria (whole numbers 1-5) + Decision rule applied
criteria=(
  "Novelty"
  "Significance"
  "Technical depth and soundness"
  "Evaluation rigor"
  "Presentation"
  "Reproducibility and artifacts"
)
for c in "${criteria[@]}"; do
  if ! grep -qE "^\|[[:space:]]*${c}[[:space:]]*\|[[:space:]]*[1-5][[:space:]]*\|" "$REPORT"; then
    fail "Missing or non-integer (1-5) score row for criterion: $c"
  fi
done

if ! grep -qE '^Decision rule applied: .+' "$REPORT"; then
  fail "Missing 'Decision rule applied:' line"
fi

# 5. ## Not verified must have content after it
nv_line=$(grep -n -F -x "## Not verified" "$REPORT" | head -n 1 | cut -d: -f1 || true)
if [[ -n "$nv_line" ]]; then
  nv_body=$(tail -n "+$((nv_line + 1))" "$REPORT" | grep -vE '^[[:space:]]*$' || true)
  if [[ -z "$nv_body" ]]; then
    fail "'## Not verified' section is empty"
  fi
fi

# 6. No unfilled template placeholders
if grep -qE '<(paper title|venue, year, track|date|Short name of the problem|rule number from criteria\.md)' "$REPORT"; then
  fail "Unfilled template placeholder found in report"
fi

if (( errors == 0 )); then
  echo "OK: $REPORT passes all report-template checks"
  exit 0
else
  echo "FAILED: $errors check(s) failed in $REPORT" >&2
  exit 1
fi
