#!/usr/bin/env bash
# Run before every commit: ./tools/check_secrets.sh
# Exits 1 if anything suspicious is found. Extend PATTERNS with your own names and IDs.
cd "$(dirname "$0")/.." || exit 1
PATTERNS=(
  '[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}'   # emails
  '\b[0-9]{14,18}\b'                                  # pixel / account style IDs
  'AW-[0-9]{6,}'                                      # Google tag ids
  'hooks\.zapier\.com'                                # webhook URLs
  'notion\.so/[0-9a-f]{20,}'                          # Notion page links
  'sk-[A-Za-z0-9]{20,}'                               # API keys
  'AKIA[0-9A-Z]{16}'                                  # AWS keys
  '\b[A-Z0-9]{13,14}\b'                               # marketplace seller-style ids
)
found=0
for p in "${PATTERNS[@]}"; do
  if grep -rEn --exclude-dir=.git --exclude=check_secrets.sh -e "$p" . ; then found=1; fi
done
[ $found -eq 0 ] && echo "Clean." || { echo "Review matches above."; exit 1; }
