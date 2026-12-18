#!/usr/bin/env python3
"""Python runner and input validator for str-competitive-moat-network-effects."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "396",
  "slug": "str-competitive-moat-network-effects",
  "title": "Evaluating Defensibility, Switching Costs, and Network Effects",
  "description": "Evaluates a company's structural competitive moat across Hamilton Helmer's 7 Powers (network effects, switching costs, scale, proprietary data, brand, counter-positioning) to guide strategy and investor narratives.",
  "category": "Startup, SaaS & Business Finance",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Product & Data Architecture",
      "detail": "Core workflows, system-of-record data stored, and proprietary datasets generated."
    },
    {
      "field": "Customer Retention & Expansion",
      "detail": "Gross retention, multi-product attach rate, and competitor win/loss reasons."
    },
    {
      "field": "Competitive Landscape",
      "detail": "Direct startups, legacy incumbents, and adjacent platform bundlers."
    },
    {
      "field": "Unit Cost Structure",
      "detail": "Marginal cost curve, distribution channel exclusivity, or regulatory licenses."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Audit Against the 7 Powers Framework",
      "actions": [
        "Score current and emerging moat strength (0-5) across Scale Economies, Network Effects, Counter-Positioning, Switching Costs, Branding, Cornered Resource, and Process Power.",
        "Separate 'aspirational future moats' from mechanisms already observable in retention or pricing power today."
      ]
    },
    {
      "stepTitle": "Test Network Effect Validity",
      "actions": [
        "Verify whether adding User N+1 measurably increases value for User 1 (direct, cross-side marketplace, or data network effect).",
        "Check for local clustering vs global network effects and measure multi-tenanting risk."
      ]
    },
    {
      "stepTitle": "Quantify Switching Costs and System-of-Record Depth",
      "actions": [
        "Measure how deeply embedded the product is in daily billing, compliance, permissions, or historical records.",
        "Estimate the realistic financial and operational cost for a customer to rip and replace the tool."
      ]
    },
    {
      "stepTitle": "Stress-Test Against Incumbent Bundling and AI",
      "actions": [
        "Identify where a larger platform could bundle a 'good-enough' version for free and how counter-positioning protects you.",
        "Evaluate whether proprietary workflow data or fine-tuned feedback loops create defensibility beyond base foundation models."
      ]
    },
    {
      "stepTitle": "Define Moat-Compounding Roadmap Actions",
      "actions": [
        "Recommend 2-3 product or GTM initiatives that deepen the highest-leverage moat over the next 12 months.",
        "Draft a crisp, honest defensibility summary for investor or board materials."
      ]
    }
  ],
  "rules": [
    "Moat Proof Test: Does the moat visibly manifest as higher Gross Margin, lower CAC, or > 90% Gross Retention vs competitors?",
    "Data Network Effect Requirement: Additional user data must measurably improve product accuracy/value for other users with diminishing returns hard to replicate.",
    "Do not claim 'Network Effects' for a single-player SaaS tool without cross-user interaction."
  ],
  "pitfalls": [
    "Claiming 'first-mover advantage' or 'better UI' as a durable competitive moat.",
    "Confusing a temporary AI wrapper feature with a proprietary data moat.",
    "Ignoring multi-tenanting (users easily using both you and a rival) in marketplace models."
  ],
  "checklist": [
    "7 Powers Competitive Moat Scorecard (Current vs 24-Month Target)",
    "Network effect and switching-cost empirical evidence audit",
    "Incumbent bundling and AI commoditization threat assessment",
    "12-month moat-compounding roadmap recommendations"
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
