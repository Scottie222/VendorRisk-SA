"""
Vendor Risk Management Tool - South Africa
Based on real SA third-party breach incidents

REAL CONTEXT:
Third-party/supply chain compromise accounted for 17% of all South African
data breaches in 2025 (IBM Cost of a Data Breach Report).

Real SA third-party breach incidents:
  - Experian SA (2020): 24 million South African records exposed
  - Dis-Chem (2022): 3.6 million customer records via third-party operator
  - TransUnion SA (2022): 54 million records, $15M ransom demand
  - MTN Group (2025): Customer PII via unknown third party - Hawks briefed

Information Regulator SA receives 150+ breach notifications per month.
Average cost of a SA data breach: R44.1 million (IBM 2025).
"""

import pandas as pd

COMPANY = {
    "name":        "Pinnacle Financial Services (Pty) Ltd",
    "industry":    "Financial Services",
    "hq":          "Sandton, Johannesburg, South Africa",
    "employees":   "1,200",
    "regulations": ["POPIA", "FSCA", "SARB", "ISO 27001:2022", "PCI DSS"],
}

RISK_DOMAINS = {
    "Data Access":            {"weight": 25, "description": "Access to personal or sensitive data"},
    "Security Controls":      {"weight": 20, "description": "Technical and organisational security measures"},
    "Contractual Compliance": {"weight": 15, "description": "POPIA operator agreement and SLA compliance"},
    "Incident Response":      {"weight": 15, "description": "Breach notification and IR capabilities"},
    "Business Continuity":    {"weight": 10, "description": "BCP and disaster recovery arrangements"},
    "Financial Stability":    {"weight": 10, "description": "Financial health and operational continuity risk"},
    "Regulatory Compliance":  {"weight": 5,  "description": "Regulatory standing and audit history"},
}

VENDORS = [
    {
        "Vendor_ID": "V-001",
        "Vendor_Name": "CloudSecure SA (Pty) Ltd",
        "Category": "Cloud Infrastructure",
        "Service": "AWS-based cloud hosting and data storage",
        "Data_Access": "POPI-regulated personal data, financial records",
        "Contract_Expiry": "2026-03-31",
        "POPIA_Operator_Agreement": True,
        "ISO_27001_Certified": True,
        "Criticality": "Critical",
        "Real_Incident_Reference": "Experian SA 2020 - cloud-based data access exploited",
        "Scores": {
            "Data Access": 4,
            "Security Controls": 5,
            "Contractual Compliance": 5,
            "Incident Response": 4,
            "Business Continuity": 4,
            "Financial Stability": 5,
            "Regulatory Compliance": 5,
        },
    },
    {
        "Vendor_ID": "V-002",
        "Vendor_Name": "DataFlow Analytics Ltd",
        "Category": "Data Processing",
        "Service": "Customer data analytics and credit scoring",
        "Data_Access": "Full customer PII - ID numbers, financial history, contact details",
        "Contract_Expiry": "2025-12-31",
        "POPIA_Operator_Agreement": True,
        "ISO_27001_Certified": False,
        "Criticality": "Critical",
        "Real_Incident_Reference": "Experian SA 2020 - data processor with bulk PII access breached",
        "Scores": {
            "Data Access": 2,
            "Security Controls": 2,
            "Contractual Compliance": 3,
            "Incident Response": 2,
            "Business Continuity": 2,
            "Financial Stability": 3,
            "Regulatory Compliance": 2,
        },
    },
    {
        "Vendor_ID": "V-003",
        "Vendor_Name": "SecureComms (Pty) Ltd",
        "Category": "Communication Services",
        "Service": "SMS, email and notification delivery platform",
        "Data_Access": "Customer contact details, transaction notifications",
        "Contract_Expiry": "2026-06-30",
        "POPIA_Operator_Agreement": True,
        "ISO_27001_Certified": False,
        "Criticality": "High",
        "Real_Incident_Reference": "Dis-Chem 2022 - third-party operator handling customer comms breached",
        "Scores": {
            "Data Access": 3,
            "Security Controls": 2,
            "Contractual Compliance": 4,
            "Incident Response": 2,
            "Business Continuity": 3,
            "Financial Stability": 3,
            "Regulatory Compliance": 3,
        },
    },
    {
        "Vendor_ID": "V-004",
        "Vendor_Name": "NetGuard Cybersecurity",
        "Category": "Security Services",
        "Service": "Managed SOC, SIEM monitoring and incident response",
        "Data_Access": "Security logs, network traffic, limited PII in logs",
        "Contract_Expiry": "2026-09-30",
        "POPIA_Operator_Agreement": True,
        "ISO_27001_Certified": True,
        "Criticality": "Critical",
        "Real_Incident_Reference": "MTN 2025 - third-party with privileged system access",
        "Scores": {
            "Data Access": 5,
            "Security Controls": 5,
            "Contractual Compliance": 5,
            "Incident Response": 5,
            "Business Continuity": 5,
            "Financial Stability": 4,
            "Regulatory Compliance": 5,
        },
    },
    {
        "Vendor_ID": "V-005",
        "Vendor_Name": "PayLink Processing SA",
        "Category": "Payment Processing",
        "Service": "PCI DSS payment gateway and card processing",
        "Data_Access": "Card data, transaction records, banking details",
        "Contract_Expiry": "2025-08-31",
        "POPIA_Operator_Agreement": False,
        "ISO_27001_Certified": False,
        "Criticality": "Critical",
        "Real_Incident_Reference": "TransUnion SA 2022 - financial data processor compromised",
        "Scores": {
            "Data Access": 1,
            "Security Controls": 2,
            "Contractual Compliance": 1,
            "Incident Response": 1,
            "Business Continuity": 2,
            "Financial Stability": 2,
            "Regulatory Compliance": 1,
        },
    },
    {
        "Vendor_ID": "V-006",
        "Vendor_Name": "HR Systems Africa",
        "Category": "HR & Payroll",
        "Service": "Cloud-based HR, payroll and employee data management",
        "Data_Access": "Employee PII - ID numbers, banking details, salary information",
        "Contract_Expiry": "2026-12-31",
        "POPIA_Operator_Agreement": True,
        "ISO_27001_Certified": False,
        "Criticality": "High",
        "Real_Incident_Reference": "Common SA pattern - HR SaaS platforms with bulk employee PII",
        "Scores": {
            "Data Access": 2,
            "Security Controls": 3,
            "Contractual Compliance": 3,
            "Incident Response": 2,
            "Business Continuity": 3,
            "Financial Stability": 3,
            "Regulatory Compliance": 3,
        },
    },
    {
        "Vendor_ID": "V-007",
        "Vendor_Name": "TechSupport Direct",
        "Category": "IT Support",
        "Service": "Level 1 and 2 IT helpdesk and remote support",
        "Data_Access": "Limited - system access logs, some employee data",
        "Contract_Expiry": "2025-11-30",
        "POPIA_Operator_Agreement": False,
        "ISO_27001_Certified": False,
        "Criticality": "Medium",
        "Real_Incident_Reference": "Common attack vector - IT support vendors with remote access",
        "Scores": {
            "Data Access": 3,
            "Security Controls": 2,
            "Contractual Compliance": 1,
            "Incident Response": 2,
            "Business Continuity": 2,
            "Financial Stability": 2,
            "Regulatory Compliance": 2,
        },
    },
    {
        "Vendor_ID": "V-008",
        "Vendor_Name": "LegalTech Compliance SA",
        "Category": "Legal & Compliance",
        "Service": "Regulatory compliance software and legal document management",
        "Data_Access": "Compliance records, limited client legal data",
        "Contract_Expiry": "2027-03-31",
        "POPIA_Operator_Agreement": True,
        "ISO_27001_Certified": True,
        "Criticality": "Medium",
        "Real_Incident_Reference": "Regulatory data - FSCA and Information Regulator reporting",
        "Scores": {
            "Data Access": 4,
            "Security Controls": 4,
            "Contractual Compliance": 5,
            "Incident Response": 4,
            "Business Continuity": 3,
            "Financial Stability": 4,
            "Regulatory Compliance": 5,
        },
    },
    {
        "Vendor_ID": "V-009",
        "Vendor_Name": "MarketReach Digital",
        "Category": "Marketing",
        "Service": "Digital marketing, email campaigns and customer analytics",
        "Data_Access": "Customer contact details, marketing preferences, segmentation data",
        "Contract_Expiry": "2026-01-31",
        "POPIA_Operator_Agreement": False,
        "ISO_27001_Certified": False,
        "Criticality": "High",
        "Real_Incident_Reference": "Dis-Chem 2022 - third-party marketing operator triggered breach",
        "Scores": {
            "Data Access": 2,
            "Security Controls": 2,
            "Contractual Compliance": 1,
            "Incident Response": 1,
            "Business Continuity": 2,
            "Financial Stability": 3,
            "Regulatory Compliance": 2,
        },
    },
    {
        "Vendor_ID": "V-010",
        "Vendor_Name": "BackupVault SA",
        "Category": "Backup & Recovery",
        "Service": "Offsite data backup, disaster recovery and archiving",
        "Data_Access": "Full backup of all company and customer data",
        "Contract_Expiry": "2026-05-31",
        "POPIA_Operator_Agreement": True,
        "ISO_27001_Certified": True,
        "Criticality": "Critical",
        "Real_Incident_Reference": "Backup vendors - high-value target holding full data copies",
        "Scores": {
            "Data Access": 5,
            "Security Controls": 4,
            "Contractual Compliance": 5,
            "Incident Response": 4,
            "Business Continuity": 5,
            "Financial Stability": 4,
            "Regulatory Compliance": 4,
        },
    },
]


def calculate_risk_score(scores):
    total = 0
    for domain, config in RISK_DOMAINS.items():
        total += scores.get(domain, 1) * config["weight"]
    return round(total / 100, 2)


def score_to_rating(score):
    if score >= 4.0:   return "Low Risk"
    elif score >= 3.0: return "Medium Risk"
    elif score >= 2.0: return "High Risk"
    else:              return "Critical Risk"


def score_to_color(score):
    if score >= 4.0:   return "#27AE60"
    elif score >= 3.0: return "#F1C40F"
    elif score >= 2.0: return "#E67E22"
    else:              return "#C0392B"


def get_vendors_df():
    rows = []
    for v in VENDORS:
        score  = calculate_risk_score(v["Scores"])
        rating = score_to_rating(score)
        row = {
            "Vendor_ID":                v["Vendor_ID"],
            "Vendor_Name":              v["Vendor_Name"],
            "Category":                 v["Category"],
            "Service":                  v["Service"],
            "Data_Access":              v["Data_Access"],
            "Criticality":              v["Criticality"],
            "POPIA_Operator_Agreement": v["POPIA_Operator_Agreement"],
            "ISO_27001_Certified":      v["ISO_27001_Certified"],
            "Contract_Expiry":          v["Contract_Expiry"],
            "Risk_Score":               score,
            "Risk_Rating":              rating,
            "Real_Incident_Reference":  v["Real_Incident_Reference"],
        }
        for domain in RISK_DOMAINS:
            row["Score_" + domain.replace(" ", "_")] = v["Scores"].get(domain, 1)
        rows.append(row)
    return pd.DataFrame(rows)


if __name__ == "__main__":
    df = get_vendors_df()
    print("Vendors loaded: " + str(len(df)))
    print("Critical Risk: " + str(len(df[df["Risk_Rating"] == "Critical Risk"])))
    print("High Risk:     " + str(len(df[df["Risk_Rating"] == "High Risk"])))
    print("Medium Risk:   " + str(len(df[df["Risk_Rating"] == "Medium Risk"])))
    print("Low Risk:      " + str(len(df[df["Risk_Rating"] == "Low Risk"])))