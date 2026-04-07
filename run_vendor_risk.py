"""
Vendor Risk Management Tool - South Africa
ISO 27001:2022 Annex A.5.19 | POPIA Section 21

Usage:
    python run_vendor_risk.py
"""

import sys, os
sys.path.insert(0, os.path.dirname(__file__))

print("=" * 65)
print("  VENDOR RISK MANAGEMENT TOOL - SOUTH AFRICA")
print("  ISO 27001:2022 A.5.19 | POPIA Section 21")
print("  Based on Real SA Third-Party Breach Incidents")
print("=" * 65)
print()

print("Loading vendor data...")
from data.vendor_data import get_vendors_df, COMPANY
df = get_vendors_df()

critical = len(df[df["Risk_Rating"] == "Critical Risk"])
high     = len(df[df["Risk_Rating"] == "High Risk"])
medium   = len(df[df["Risk_Rating"] == "Medium Risk"])
low      = len(df[df["Risk_Rating"] == "Low Risk"])
no_popia = len(df[df["POPIA_Operator_Agreement"] == False])

print("  Company:  " + COMPANY["name"])
print("  Vendors:  " + str(len(df)) + " across " + str(df["Category"].nunique()) + " categories")
print("  Critical: " + str(critical) + " | High: " + str(high) + " | Medium: " + str(medium) + " | Low: " + str(low))
print("  Missing POPIA Operator Agreements: " + str(no_popia))
print()

print("Running vendor risk scoring and charts...")
from scripts.vendor_scoring import run as run_scoring
run_scoring()
print()

print("Generating vendor risk report...")
from scripts.generate_report import run as run_report
run_report()
print()

print("=" * 65)
print("  ALL OUTPUTS GENERATED")
print("=" * 65)
print()
print("  outputs/reports/")
print("     vendor_risk_register.csv  - Full vendor risk register")
print("     vendor_risk_report.md     - Executive risk report")
print()
print("  outputs/charts/")
print("     vendor_risk_dashboard.png - 4-panel risk dashboard")
print("     vendor_domain_heatmap.png - Security domain heatmap")
print()

critical_vendors = df[df["Risk_Rating"] == "Critical Risk"]["Vendor_Name"].tolist()
no_popia_vendors = df[df["POPIA_Operator_Agreement"] == False]["Vendor_Name"].tolist()

print("  CRITICAL RISK VENDORS (" + str(len(critical_vendors)) + "):")
for v in critical_vendors:
    print("     - " + v)
print()
print("  MISSING POPIA AGREEMENTS (" + str(len(no_popia_vendors)) + "):")
for v in no_popia_vendors:
    print("     - " + v)
print()
print("  SA CONTEXT:")
print("     17% of SA breaches involve third-party vendors (IBM 2025)")
print("     R44.1M average cost of a SA data breach (IBM 2025)")
print("     150+ breach notifications/month to Information Regulator")
print()
print("  REAL INCIDENTS REFERENCED:")
print("     Experian SA 2020 - 24M records via third-party access")
print("     Dis-Chem 2022 - 3.6M records via third-party operator")
print("     TransUnion SA 2022 - 54M records, R15M ransom")
print("     MTN Group 2025 - customer PII via unknown third party")