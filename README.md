# Ujima AI 🌾🤝
**Ethical, Harvest-Aligned Lending for SACCOs**

[![Live Website](https://img.shields.io/badge/Live-Website-brightgreen?style=for-the-badge&logo=vercel)](https://ujima-project.vercel.app/)
[![View Presentation](https://img.shields.io/badge/View-Presentation-purple?style=for-the-badge&logo=canva)](https://canva.link/k0bvyla1saz29hh)

---

## 🌟 Overview
**Ujima AI** is a bias-aware, multi-agent system designed to empower Savings and Credit Cooperative Organizations (SACCOs). Traditional lending algorithms often penalize informal traders and farmers due to urban-centric training data and rigid repayment schedules. 

Ujima AI bridges this gap by aligning loan repayments with agricultural harvest cycles, enforcing strict human-in-the-loop oversight, and ensuring data sovereignty under African governance.

## 🚀 The Problem vs. The Solution
### The Problem
*   **Historical Bias:** Market Vendor approval rate sits at **32%**, compared to **78%** for Formal Employees.
*   **Rigid Repayments:** Standard monthly schedules ignore seasonal agricultural income (e.g., Maize harvests in July-August & Nov-Dec).
*   **Data Extraction:** Training data often overrepresents formal employment and ignores informal trading patterns.

### The Ujima Solution
*   **Harvest-Aligned Repayments:** Flexible schedules (e.g., low payments during planting, higher during harvest).
*   **Human-Centric AI:** AI screens and prepares briefings, but humans make the final ethical decisions.
*   **Data Sovereignty:** Data retained under African governance (OASIS framework).

## 🤖 The Ujima Agent Crew
Built on a multi-agent architecture (designed for CrewAI), the system delegates tasks across three specialized agents:

| Agent | Role | Capabilities | Restrictions |
| :--- | :--- | :--- | :--- |
| **Scout** | Financial Literacy Coach | Savings advice, harvest reminders, financial education. | ❌ Cannot approve/deny loans or recommend products. |
| **Guardian** | Loan Triage Officer | Analyze income, check repayment capacity, identify risk. | ❌ Cannot approve loans > KES 15,000 or override humans. |
| **Hunter** | Human Coordinator | Summarize applications, generate briefing packets, match to officers. | ❌ Cannot approve/deny loans. |

## ⚙️ Workflow & Escalation Triggers
1. **Member Request** ➡️ **Scout Agent** *(Checks for financial stress & educates)*
2. ➡️ **Guardian Agent** *(Evaluates application & capacity)*
3. **Escalation Check:**
   * If `Loan <= KES 15,000`: Continue automated screening.
   * If `Loan > KES 15,000`: Send to **Hunter Agent**.
4. ➡️ **Hunter Agent** *(Creates comprehensive briefing packet)*
5. ➡️ **Human Loan Officer** *(Makes final, bias-checked decision)*

*Note: Mandatory human oversight is required for all loans > KES 50,000, appeals, hardship cases, and bias reviews.*

## 🛡️ Ethical Guardrails & Frameworks
Ujima AI is built on rigorous ethical frameworks to ensure fairness, transparency, and dignity:
*   **ETHOS:** Equity, Transparency, Human Wellbeing, Ownership, Sovereignty.
*   **OASIS:** Opt-in consent, Anonymization, Sovereignty (African servers), Intentional Retention (180-day deletion), Security.
*   **PRIDE:** Pause Points, Review Cadence, Interpretability, Disagreement Rights, Elders Council.
*   **4D Fluency:** Delegation, Description, Discernment, Diligence.
*   **HORIZON Scan:** Continuous monitoring for Historical Harm, Opportunity Costs, and Ripple Effects.

## 📊 Projected Impact
*   📈 **Financial Inclusion:** +20% to +40% increase in approval rates for informal traders.
*   ⏱️ **Time Savings:** 5-10 hours saved weekly for loan officers.
*   ⚖️ **Bias Reduction:** 25% reduction in occupation-based disparities.
*   🌍 **Data Sovereignty:** 95%+ of data retained under African governance.

## 📂 Repository Structure
```text
Ujima_project/
├── diagrams/       # System architecture and workflow diagrams
├── notes/          # Core logic, frameworks (ETHOS, OASIS, PRIDE), and red team tests
├── prototypes/     # CrewAI build checklist, prototype plans, and agent outputs
└── index.html      # Frontend landing page and interactive demo
