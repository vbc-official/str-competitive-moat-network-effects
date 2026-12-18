import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
