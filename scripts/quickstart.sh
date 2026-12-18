#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="396"
SKILL_SLUG="str-competitive-moat-network-effects"
REPO_URL="https://github.com/vbc-official/str-competitive-moat-network-effects.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Product & Data Architecture" "Core workflows, system-of-record data stored, and proprietary datasets generated."
  printf '  - %s: %s\n' "Customer Retention & Expansion" "Gross retention, multi-product attach rate, and competitor win/loss reasons."
  printf '  - %s: %s\n' "Competitive Landscape" "Direct startups, legacy incumbents, and adjacent platform bundlers."
  printf '  - %s: %s\n' "Unit Cost Structure" "Marginal cost curve, distribution channel exclusivity, or regulatory licenses."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] 7 Powers Competitive Moat Scorecard (Current vs 24-Month Target)"
  printf '%s\n' "2. [ ] Network effect and switching-cost empirical evidence audit"
  printf '%s\n' "3. [ ] Incumbent bundling and AI commoditization threat assessment"
  printf '%s\n' "4. [ ] 12-month moat-compounding roadmap recommendations"
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
