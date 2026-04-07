# Vendor Risk Management Tool – South Africa
## ISO 27001:2022 Annex A.5.19 | POPIA Section 21 | Based on Real SA Third-Party Breaches

![Python](https://img.shields.io/badge/Python-3.8+-blue)
![ISO 27001](https://img.shields.io/badge/ISO-27001:2022-teal)
![POPIA](https://img.shields.io/badge/Regulation-POPIA-green)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen)

A Python-based third-party vendor risk management tool built for South African
organisations. It scores 10 vendors across 7 weighted security domains, identifies
POPIA Section 21 compliance gaps, flags missing ISO 27001 certifications, tracks
contract expiry dates and generates both a vendor risk register and a full executive
risk report — all grounded in real South African breach incidents.

---

## Why Third-Party Risk Is South Africa's Biggest GRC Problem

Third-party and supply chain compromise is not a theoretical risk in South Africa
— it is the documented root cause of some of the country's most damaging breaches.

According to the **IBM Cost of a Data Breach Report 2025**, third-party vendor or
supply chain compromise accounted for **17% of all South African data breaches**.
The **Information Regulator of South Africa** now receives **150+ breach
notifications per month** — up from just 56 per month in 2023. The average cost
of a single SA data breach reached **R44.1 million in 2025**.

### Real South African Third-Party Breach Incidents

Every vendor in this tool is mapped to a real SA breach incident:

| Incident | Year | What Happened | Impact |
|---|---|---|---|
| **Experian SA** | 2020 | An unknown actor social-engineered Experian into releasing bulk consumer data to a fraudulent third party. No systems were technically hacked — weak third-party identity verification was the attack vector. | 24 million South Africans and 793,749 businesses exposed |
| **Dis-Chem** | 2022 | A third-party operator responsible for handling Dis-Chem customer communications was breached. The operator had access to customer contact details, names and email addresses. | 3.6 million customer records exposed |
| **TransUnion SA** | 2022 | Cybercriminal group N4ughtySecTU breached TransUnion via compromised third-party access credentials, gaining access to 54 million personal records including those of President Cyril Ramaphosa. | 54 million records, $15M ransom demanded |
| **MTN Group** | 2025 | An unknown third party claimed unauthorised access to customer personal information in certain markets. MTN's core network and billing systems were not affected — only systems accessible via third-party relationships. Hawks and SAPS cybercrime units were briefed. | Customer PII compromised across multiple markets |

**The pattern is clear:** In every one of these incidents, the attacker did not
breach the primary organisation directly. They went through a vendor, operator
or third-party relationship. This is exactly what ISO 27001:2022 Annex A.5.19
and POPIA Section 21 are designed to prevent.

---

## What This Tool Does

Running one command generates a complete vendor risk management suite:
```bash
python run_vendor_risk.py
```

### What Gets Generated

| Output | Location | Description |
|---|---|---|
| `vendor_risk_register.csv` | outputs/reports/ | Full vendor risk register with scores, ratings, POPIA status, ISO certification and contract expiry for all 10 vendors |
| `vendor_risk_report.md` | outputs/reports/ | Full executive risk report with summary, critical vendor findings, POPIA gap analysis and remediation roadmap |
| `vendor_risk_dashboard.png` | outputs/charts/ | 4-panel dashboard showing risk distribution, vendor scores, compliance status and category risk |
| `vendor_domain_heatmap.png` | outputs/charts/ | Colour-coded heatmap of all 10 vendors scored across all 7 security domains |

---

## How the Risk Scoring Works

Each vendor is scored **1 to 5** across **7 weighted security domains**.
The weighted average produces a final risk score which maps to a risk rating.

### The 7 Domains

| Domain | Weight | What It Measures |
|---|---|---|
| **Data Access** | 25% | What personal or sensitive data does the vendor access? ID numbers, financial data and health records score lowest. |
| **Security Controls** | 20% | Does the vendor have MFA, encryption, endpoint protection, SIEM and vulnerability management in place? |
| **Contractual Compliance** | 15% | Is there a signed POPIA operator agreement? Are SLAs and security requirements documented? |
| **Incident Response** | 15% | Can the vendor detect and notify of a breach within the POPIA Section 22 timeframe? Do they have a tested IR plan? |
| **Business Continuity** | 10% | Does the vendor have BCP and DR arrangements? What is their RTO if they go down? |
| **Financial Stability** | 10% | Is the vendor financially stable? A vendor going out of business mid-contract is an operational risk. |
| **Regulatory Compliance** | 5% | What is the vendor's regulatory standing? Any prior Information Regulator findings or FSCA sanctions? |

### Risk Ratings

| Score | Rating | Required Action |
|---|---|---|
| 4.0 – 5.0 | **Low Risk** | Annual review — maintain monitoring |
| 3.0 – 3.9 | **Medium Risk** | Remediation plan within 90 days |
| 2.0 – 2.9 | **High Risk** | Remediation plan within 30 days |
| Below 2.0 | **Critical Risk** | Immediate action or contract termination |

---

## The 10 Vendors Assessed

| Vendor | Category | Criticality | Risk Rating | POPIA | ISO 27001 |
|---|---|---|---|---|---|
| CloudSecure SA | Cloud Infrastructure | Critical | Low Risk | Yes | Yes |
| DataFlow Analytics | Data Processing | Critical | High Risk | Yes | No |
| SecureComms | Communication Services | High | High Risk | Yes | No |
| NetGuard Cybersecurity | Security Services | Critical | Low Risk | Yes | Yes |
| PayLink Processing SA | Payment Processing | Critical | **Critical Risk** | **NO** | **NO** |
| HR Systems Africa | HR & Payroll | High | High Risk | Yes | No |
| TechSupport Direct | IT Support | Medium | High Risk | **NO** | **NO** |
| LegalTech Compliance SA | Legal & Compliance | Medium | Low Risk | Yes | Yes |
| MarketReach Digital | Marketing | High | **Critical Risk** | **NO** | **NO** |
| BackupVault SA | Backup & Recovery | Critical | Low Risk | Yes | Yes |

### Key Findings

- **2 Critical Risk vendors** — PayLink Processing SA and MarketReach Digital
  require immediate remediation or contract termination
- **3 vendors have no POPIA Operator Agreement** — a direct POPIA Section 21
  violation that exposes Pinnacle Financial Services to regulatory action
- **4 High Risk vendors** — remediation plans required within 30 days
- **PayLink Processing SA** is the most dangerous vendor — processes card data
  and banking details with no POPIA agreement, no ISO 27001 certification and
  weak security controls across every domain

---

## POPIA Section 21 — What the Law Requires

POPIA Section 21 states that a responsible party may only use an operator that
provides sufficient guarantees regarding their ability to process personal
information with integrity and confidentiality. A **written operator agreement**
is mandatory and must include:

- Processing only on the instruction of the responsible party
- Treating personal information as confidential
- Implementing appropriate security measures (POPIA Section 19)
- Notifying the responsible party of any breach immediately

Three vendors in this assessment — PayLink Processing SA, TechSupport Direct and
MarketReach Digital — are processing personal information without signed operator
agreements. This is a current, active POPIA violation.

---

## Project Structure
VendorRisk-SA/
│
├── data/
│   └── vendor_data.py          # 10 vendors, scoring methodology, SA context
│                               # RISK_DOMAINS with weights, VENDORS list with
│                               # real breach references, scoring functions
│
├── scripts/
│   ├── vendor_scoring.py       # Weighted scoring engine, 4-panel dashboard,
│   │                           # domain heatmap, CSV export
│   └── generate_report.py      # Executive risk report with remediation roadmap
│
├── outputs/
│   ├── reports/                # vendor_risk_register.csv, vendor_risk_report.md
│   └── charts/                 # vendor_risk_dashboard.png, vendor_domain_heatmap.png
│
├── run_vendor_risk.py          # Single command to run everything
├── requirements.txt            # matplotlib, pandas only
└── README.md

---

## How to Run
```bash
# Clone the repo
git clone https://github.com/Scottie222/VendorRisk-SA.git
cd VendorRisk-SA

# Install dependencies
pip install -r requirements.txt

# Run the full tool
python run_vendor_risk.py
```

---

## ISO 27001:2022 Alignment

| Clause | Requirement | How This Project Addresses It |
|---|---|---|
| **A.5.19** | Information security in supplier relationships | Vendor risk scoring across 7 weighted domains |
| **A.5.20** | Addressing security within supplier agreements | POPIA operator agreement tracking and gap report |
| **A.5.21** | Managing information security in the ICT supply chain | Real SA breach references mapped to each vendor |
| **A.5.22** | Monitoring, review and change management of supplier services | Contract expiry tracking and annual review schedule |

---

## Regulatory Compliance Coverage

| Regulation | Relevance |
|---|---|
| **POPIA Section 21** | Mandatory written operator agreements for all vendors processing personal information |
| **POPIA Section 19** | Security measures required from operators — assessed in Security Controls domain |
| **POPIA Section 22** | Breach notification capability assessed in Incident Response domain |
| **ISO 27001:2022 A.5.19** | Formal supplier security programme requirement |
| **FSCA** | Financial sector regulatory compliance assessed for all financial service vendors |

---

## References

1. IBM Cost of a Data Breach Report 2025 — South Africa findings
2. Information Regulator SA — https://inforegulator.org.za
3. POPIA Act 4 of 2013 — https://www.justice.gov.za/inforeg
4. Experian SA breach coverage — MyBroadband 2020
5. Dis-Chem breach — Information Regulator enforcement 2022
6. TransUnion SA breach — ITWeb 2022
7. MTN Group breach disclosure — April 2025

---

## Related GRC Portfolio Projects

| Project | Description |
|---|---|
| [StandardBank-Risk-Assessment](https://github.com/Scottie222/StandardBank-Risk-Assessment) | ISO 27001 Risk Assessment — Experian SA breach 2020 |
| [MTN-ISMS-Audit](https://github.com/Scottie222/MTN-ISMS-Audit) | Internal Audit Tool — MTN SA breach April 2025 |
| [OpenVantage-ISMS](https://github.com/Scottie222/OpenVantage-ISMS) | Full ISO 27001:2022 ISMS Documentation Suite |
| [POPIA-GDPR-Compliance-Tracker](https://github.com/Scottie222/POPIA-GDPR-Compliance-Tracker) | Automated POPIA/GDPR compliance scoring |
| [LifeHealthcare-BCP](https://github.com/Scottie222/LifeHealthcare-BCP) | BCP/DR Tool — Life Healthcare ransomware 2020 |

---

*Built by Bakithi Scott Ngcampalala | Junior Security Administrator @ Open Vantage*
*LinkedIn: https://www.linkedin.com/in/bakithi-scott-ngcampalala-0051a4105*

Tell me when saved then run:
pip install matplotlib pandas
then:
python run_vendor_risk.py