"""
Vendor Risk - Report Generator
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from datetime import date
from data.vendor_data import get_vendors_df, RISK_DOMAINS, COMPANY

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'outputs', 'reports')
os.makedirs(OUTPUT_DIR, exist_ok=True)
TODAY = date.today().strftime("%d %B %Y")


def generate_vendor_risk_report(df):
    critical   = df[df["Risk_Rating"] == "Critical Risk"]
    high       = df[df["Risk_Rating"] == "High Risk"]
    medium     = df[df["Risk_Rating"] == "Medium Risk"]
    low        = df[df["Risk_Rating"] == "Low Risk"]
    no_popia   = df[df["POPIA_Operator_Agreement"] == False]
    no_iso     = df[df["ISO_27001_Certified"] == False]
    expiring   = df[df["Contract_Expiry"] <= "2025-12-31"]

    L = []
    L.append("# Vendor Risk Management Report")
    L.append("## " + COMPANY["name"])
    L.append("")
    L.append("| Field | Detail |")
    L.append("|---|---|")
    L.append("| **Document ID** | VRM-001 |")
    L.append("| **Version** | v1.0 |")
    L.append("| **Date** | " + TODAY + " |")
    L.append("| **Framework** | ISO 27001:2022 Annex A.5.19 / A.5.20 / A.5.21 |")
    L.append("| **Regulation** | POPIA Act 4 of 2013 - Section 21 Operator Agreements |")
    L.append("| **Classification** | CONFIDENTIAL - INTERNAL |")
    L.append("")
    L.append("---")
    L.append("")
    L.append("## 1. Executive Summary")
    L.append("")
    L.append(
        "This report presents the results of the third-party vendor risk assessment "
        "conducted for " + COMPANY["name"] + ". The assessment covers " +
        str(len(df)) + " vendors across " + str(df["Category"].nunique()) +
        " service categories and evaluates each vendor against 7 risk domains "
        "aligned to ISO 27001:2022 Annex A.5.19 and POPIA Section 21."
    )
    L.append("")
    L.append("### SA Context")
    L.append("")
    L.append(
        "Third-party and supply chain compromise accounted for **17% of all South "
        "African data breaches in 2025** (IBM Cost of a Data Breach Report). "
        "The Information Regulator now receives **150+ breach notifications per month**. "
        "The average SA breach costs **R44.1 million**."
    )
    L.append("")
    L.append("### Risk Summary")
    L.append("")
    L.append("| Risk Rating | Vendor Count | Action Required |")
    L.append("|---|---|---|")
    L.append("| Critical Risk | " + str(len(critical)) + " | Immediate remediation or contract termination |")
    L.append("| High Risk | " + str(len(high)) + " | Remediation plan within 30 days |")
    L.append("| Medium Risk | " + str(len(medium)) + " | Remediation plan within 90 days |")
    L.append("| Low Risk | " + str(len(low)) + " | Annual review - maintain monitoring |")
    L.append("")
    L.append("### Compliance Gaps")
    L.append("")
    L.append("| Gap | Count | Risk |")
    L.append("|---|---|---|")
    L.append("| Missing POPIA Operator Agreements | " + str(len(no_popia)) + " | HIGH - POPIA Section 21 violation risk |")
    L.append("| No ISO 27001 Certification | " + str(len(no_iso)) + " | MEDIUM - unverified security controls |")
    L.append("| Contracts expiring by Dec 2025 | " + str(len(expiring)) + " | MEDIUM - renewal with security clauses required |")
    L.append("")
    L.append("---")
    L.append("")
    L.append("## 2. Critical Risk Vendors - Immediate Action Required")
    L.append("")
    L.append("| Vendor | Category | Risk Score | Key Issues | Action |")
    L.append("|---|---|---|---|---|")

    for _, v in critical.iterrows():
        issues = []
        if not v["POPIA_Operator_Agreement"]:
            issues.append("No POPIA agreement")
        if not v["ISO_27001_Certified"]:
            issues.append("Not ISO 27001 certified")
        if v["Score_Security_Controls"] <= 2:
            issues.append("Weak security controls")
        L.append(
            "| " + v["Vendor_Name"] + " | " + v["Category"] + " | " +
            str(v["Risk_Score"]) + "/5 | " +
            ", ".join(issues[:2]) + " | Immediate remediation |"
        )

    L.append("")
    L.append("---")
    L.append("")
    L.append("## 3. Full Vendor Risk Register")
    L.append("")
    L.append("| ID | Vendor | Category | Criticality | Risk Score | Rating | POPIA | ISO 27001 |")
    L.append("|---|---|---|---|---|---|---|---|")

    for _, v in df.sort_values("Risk_Score").iterrows():
        popia = "Yes" if v["POPIA_Operator_Agreement"] else "NO"
        iso   = "Yes" if v["ISO_27001_Certified"] else "NO"
        L.append(
            "| " + v["Vendor_ID"] + " | " + v["Vendor_Name"] + " | " +
            v["Category"] + " | " + v["Criticality"] + " | " +
            str(v["Risk_Score"]) + " | " + v["Risk_Rating"] + " | " +
            popia + " | " + iso + " |"
        )

    L.append("")
    L.append("---")
    L.append("")
    L.append("## 4. POPIA Section 21 Compliance")
    L.append("")
    L.append(
        "POPIA Section 21 requires that where a responsible party uses an operator "
        "to process personal information, a written operator agreement is mandatory."
    )
    L.append("")
    L.append("### Vendors Without POPIA Operator Agreements")
    L.append("")
    L.append("| Vendor | Category | Data Access | Risk |")
    L.append("|---|---|---|---|")

    for _, v in no_popia.iterrows():
        L.append(
            "| " + v["Vendor_Name"] + " | " + v["Category"] + " | " +
            v["Data_Access"][:60] + " | " + v["Risk_Rating"] + " |"
        )

    L.append("")
    L.append("---")
    L.append("")
    L.append("## 5. Remediation Roadmap")
    L.append("")
    L.append("| Priority | Action | Affected Vendors | Deadline |")
    L.append("|---|---|---|---|")
    L.append("| Critical | Obtain POPIA Operator Agreements | " + ", ".join(no_popia["Vendor_ID"].tolist()) + " | 30 days |")
    L.append("| Critical | Remediate Critical Risk vendors | " + ", ".join(critical["Vendor_ID"].tolist()) + " | 30 days |")
    L.append("| High | Remediate High Risk vendors | " + ", ".join(high["Vendor_ID"].tolist()) + " | 60 days |")
    L.append("| Medium | Renew expiring contracts with security clauses | " + ", ".join(expiring["Vendor_ID"].tolist()) + " | 90 days |")
    L.append("")
    L.append("---")
    L.append("")
    L.append("## 6. Real SA Incident References")
    L.append("")
    L.append("| Incident | Year | Third-Party Vector | SA Impact |")
    L.append("|---|---|---|---|")
    L.append("| Experian SA | 2020 | Data processor with bulk PII access | 24M South Africans exposed |")
    L.append("| Dis-Chem | 2022 | Third-party marketing operator | 3.6M customer records |")
    L.append("| TransUnion SA | 2022 | Third-party system access | 54M records, R15M ransom |")
    L.append("| MTN Group | 2025 | Unknown third-party access | Customer PII - Hawks briefed |")
    L.append("")
    L.append("---")
    L.append("")
    L.append("*" + COMPANY["name"] + " | Vendor Risk Report VRM-001 | " + TODAY + "*")
    L.append("*Classification: CONFIDENTIAL - INTERNAL*")
    L.append("")
    L.append("**ISO 27001:2022 Controls Addressed:**")
    L.append("- Annex A.5.19 - Information security in supplier relationships")
    L.append("- Annex A.5.20 - Addressing security within supplier agreements")
    L.append("- Annex A.5.21 - Managing information security in ICT supply chain")
    L.append("- Annex A.5.22 - Monitoring, review and change management of supplier services")

    path = os.path.join(OUTPUT_DIR, "vendor_risk_report.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(L))
    print("  Vendor risk report saved")
    return path


def run():
    print("\n  Generating vendor risk reports...")
    df = get_vendors_df()
    generate_vendor_risk_report(df)


if __name__ == "__main__":
    run()