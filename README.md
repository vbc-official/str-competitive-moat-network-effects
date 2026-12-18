# Evaluating Defensibility, Switching Costs, and Network Effects (Đánh giá lợi thế cạnh tranh bền vững, chi phí chuyển đổi và hiệu ứng mạng lưới)

> **Category / Danh mục:** Startup, SaaS & Business Finance | **Repository:** `vbc-official/str-competitive-moat-network-effects` | **License:** MIT

- **EN:** Evaluates a company's structural competitive moat across Hamilton Helmer's 7 Powers (network effects, switching costs, scale, proprietary data, brand, counter-positioning) to guide strategy and investor narratives.
- **VI:** **Đánh giá lợi thế cạnh tranh bền vững, chi phí chuyển đổi và hiệu ứng mạng lưới** - Phân tích hào kinh tế cấu trúc của doanh nghiệp theo khung 7 Powers của Hamilton Helmer (hiệu ứng mạng lưới, chi phí chuyển đổi, quy mô, dữ liệu độc quyền, thương hiệu, định vị đối nghịch).

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Evaluating Defensibility, Switching Costs, and Network Effects** (**Đánh giá lợi thế cạnh tranh bền vững, chi phí chuyển đổi và hiệu ứng mạng lưới**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Stress-testing defensibility before a Series A/B pitch or strategic investment memo.
- Assessing whether AI commoditization or big-tech bundling threatens current product margins.
- Prioritizing product roadmap bets that compound long-term switching costs rather than easily copied features.

**Sample Prompts (EN / VI):**
- *"Use `str-competitive-moat-network-effects` to execute Evaluating Defensibility, Switching Costs, and Network Effects for my current project."*
- *"Áp dụng skill `str-competitive-moat-network-effects` (Đánh giá lợi thế cạnh tranh bền vững, chi phí chuyển đổi và hiệu ứng mạng lưới) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Evaluating Defensibility, Switching Costs, and Network Effects."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Features are not a moat; true moats create a persistent barrier that raises competitor acquisition costs or lowers your unit costs.
- Distinguish true network effects (value per user rises nonlinearly with more users) from mere viral marketing or scale.
- Quantify switching costs in concrete migration hours, workflow lock-in, and data loss risk.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Product & Data Architecture** | Core workflows, system-of-record data stored, and proprietary datasets generated. |
| **Customer Retention & Expansion** | Gross retention, multi-product attach rate, and competitor win/loss reasons. |
| **Competitive Landscape** | Direct startups, legacy incumbents, and adjacent platform bundlers. |
| **Unit Cost Structure** | Marginal cost curve, distribution channel exclusivity, or regulatory licenses. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Product & Data Architecture": "<Core workflows, system-of-record data stored, an>",
  "Customer Retention & Expansion": "<Gross retention, multi-product attach rate, and >",
  "Competitive Landscape": "<Direct startups, legacy incumbents, and adjacent>",
  "Unit Cost Structure": "<Marginal cost curve, distribution channel exclus>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Audit Against the 7 Powers Framework
  - Score current and emerging moat strength (0-5) across Scale Economies, Network Effects, Counter-Positioning, Switching Costs, Branding, Cornered Resource, and Process Power.
  - Separate 'aspirational future moats' from mechanisms already observable in retention or pricing power today.

### Step 2: Test Network Effect Validity
  - Verify whether adding User N+1 measurably increases value for User 1 (direct, cross-side marketplace, or data network effect).
  - Check for local clustering vs global network effects and measure multi-tenanting risk.

### Step 3: Quantify Switching Costs and System-of-Record Depth
  - Measure how deeply embedded the product is in daily billing, compliance, permissions, or historical records.
  - Estimate the realistic financial and operational cost for a customer to rip and replace the tool.

### Step 4: Stress-Test Against Incumbent Bundling and AI
  - Identify where a larger platform could bundle a 'good-enough' version for free and how counter-positioning protects you.
  - Evaluate whether proprietary workflow data or fine-tuned feedback loops create defensibility beyond base foundation models.

### Step 5: Define Moat-Compounding Roadmap Actions
  - Recommend 2-3 product or GTM initiatives that deepen the highest-leverage moat over the next 12 months.
  - Draft a crisp, honest defensibility summary for investor or board materials.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Moat Proof Test: Does the moat visibly manifest as higher Gross Margin, lower CAC, or > 90% Gross Retention vs competitors?
- Data Network Effect Requirement: Additional user data must measurably improve product accuracy/value for other users with diminishing returns hard to replicate.
- Do not claim 'Network Effects' for a single-player SaaS tool without cross-user interaction.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Claiming 'first-mover advantage' or 'better UI' as a durable competitive moat.
- [!] Confusing a temporary AI wrapper feature with a proprietary data moat.
- [!] Ignoring multi-tenanting (users easily using both you and a rival) in marketplace models.

### Verification Checklist
- [ ] 7 Powers Competitive Moat Scorecard (Current vs 24-Month Target)
- [ ] Network effect and switching-cost empirical evidence audit
- [ ] Incumbent bundling and AI commoditization threat assessment
- [ ] 12-month moat-compounding roadmap recommendations

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/str-competitive-moat-network-effects.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\str-competitive-moat-network-effects` (Windows) or `~/.gemini/config/plugins/str-competitive-moat-network-effects` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/str-competitive-moat-network-effects/` into `.agents/skills/str-competitive-moat-network-effects` or `.claude/skills/str-competitive-moat-network-effects`.

### Repository Layout / Cấu trúc tệp
```text
str-competitive-moat-network-effects/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/str-competitive-moat-network-effects/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
