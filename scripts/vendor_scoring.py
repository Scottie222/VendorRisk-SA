"""
Vendor Risk - Scoring Engine & Dashboard Charts
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from data.vendor_data import get_vendors_df, RISK_DOMAINS, COMPANY

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'outputs')
os.makedirs(os.path.join(OUTPUT_DIR, 'charts'), exist_ok=True)
os.makedirs(os.path.join(OUTPUT_DIR, 'reports'), exist_ok=True)

DARK   = "#1A1A2E"
PANEL  = "#16213E"
WHITE  = "#FFFFFF"
YELLOW = "#FFD700"

RISK_COLORS = {
    "Critical Risk": "#C0392B",
    "High Risk":     "#E67E22",
    "Medium Risk":   "#F1C40F",
    "Low Risk":      "#27AE60",
}


def score_to_color_simple(score):
    if score >= 4.0:   return "Low Risk"
    elif score >= 3.0: return "Medium Risk"
    elif score >= 2.0: return "High Risk"
    else:              return "Critical Risk"


def generate_vendor_dashboard(df):
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    fig.patch.set_facecolor(DARK)
    for ax in axes.flat:
        ax.set_facecolor(PANEL)

    # Chart 1: Risk rating donut
    rating_counts = df["Risk_Rating"].value_counts().reindex(
        ["Critical Risk", "High Risk", "Medium Risk", "Low Risk"], fill_value=0)
    colors1 = [RISK_COLORS[r] for r in rating_counts.index]
    wedges, _, autotexts = axes[0,0].pie(
        rating_counts.values, labels=None, colors=colors1,
        autopct="%1.0f%%", startangle=90, pctdistance=0.75,
        wedgeprops=dict(width=0.5, edgecolor=DARK, linewidth=2))
    for at in autotexts:
        at.set_color(WHITE)
        at.set_fontsize(11)
        at.set_fontweight("bold")
    axes[0,0].legend(wedges,
                     [r + " (" + str(v) + ")" for r, v in
                      zip(rating_counts.index, rating_counts.values)],
                     facecolor=DARK, labelcolor=WHITE, edgecolor=YELLOW,
                     fontsize=8, loc="lower center", bbox_to_anchor=(0.5, -0.08))
    axes[0,0].set_title("Vendor Risk Distribution",
                        color=YELLOW, fontsize=11, fontweight="bold")
    axes[0,0].text(0, 0, str(len(df)) + "\nVendors",
                   ha="center", va="center", color=WHITE,
                   fontsize=12, fontweight="bold")

    # Chart 2: Risk score per vendor
    df_sorted = df.sort_values("Risk_Score")
    colors2 = [RISK_COLORS[r] for r in df_sorted["Risk_Rating"]]
    bars = axes[0,1].barh(df_sorted["Vendor_Name"], df_sorted["Risk_Score"],
                          color=colors2, alpha=0.9, edgecolor=WHITE, linewidth=0.3)
    axes[0,1].axvline(x=4.0, color="#27AE60", linestyle="--", alpha=0.5)
    axes[0,1].axvline(x=3.0, color="#F1C40F", linestyle="--", alpha=0.5)
    axes[0,1].axvline(x=2.0, color="#E67E22", linestyle="--", alpha=0.5)
    axes[0,1].set_xlabel("Risk Score (1=Poor, 5=Excellent)", color=WHITE, fontsize=9)
    axes[0,1].set_title("Vendor Risk Scores", color=YELLOW, fontsize=11, fontweight="bold")
    axes[0,1].tick_params(colors=WHITE, labelsize=7)
    axes[0,1].set_xlim(0, 5.5)
    for sp in axes[0,1].spines.values():
        sp.set_edgecolor("#334455")
    for bar, score in zip(bars, df_sorted["Risk_Score"]):
        axes[0,1].text(score + 0.05, bar.get_y() + bar.get_height()/2,
                       str(score), va="center", color=WHITE,
                       fontsize=8, fontweight="bold")

    # Chart 3: POPIA and ISO compliance
    popia_yes = len(df[df["POPIA_Operator_Agreement"] == True])
    popia_no  = len(df[df["POPIA_Operator_Agreement"] == False])
    iso_yes   = len(df[df["ISO_27001_Certified"] == True])
    iso_no    = len(df[df["ISO_27001_Certified"] == False])
    categories = ["POPIA\nOperator\nAgreement", "ISO 27001\nCertified"]
    yes_vals   = [popia_yes, iso_yes]
    no_vals    = [popia_no, iso_no]
    x = np.arange(len(categories))
    w = 0.35
    axes[1,0].bar(x - w/2, yes_vals, w, label="Yes",
                  color="#27AE60", alpha=0.9, edgecolor=WHITE, linewidth=0.5)
    axes[1,0].bar(x + w/2, no_vals, w, label="No",
                  color="#C0392B", alpha=0.9, edgecolor=WHITE, linewidth=0.5)
    axes[1,0].set_xticks(x)
    axes[1,0].set_xticklabels(categories, color=WHITE, fontsize=9)
    axes[1,0].set_title("POPIA & ISO 27001 Compliance",
                        color=YELLOW, fontsize=11, fontweight="bold")
    axes[1,0].set_ylabel("Number of Vendors", color=WHITE, fontsize=9)
    axes[1,0].legend(facecolor=DARK, labelcolor=WHITE,
                     edgecolor=YELLOW, fontsize=9)
    axes[1,0].tick_params(colors=WHITE)
    for sp in axes[1,0].spines.values():
        sp.set_edgecolor("#334455")
    for bar in axes[1,0].patches:
        h = bar.get_height()
        if h > 0:
            axes[1,0].text(bar.get_x() + bar.get_width()/2, h + 0.05,
                           str(int(h)), ha="center", color=WHITE,
                           fontsize=11, fontweight="bold")

    # Chart 4: Risk by category
    cat_risk = df.groupby("Category")["Risk_Score"].mean().sort_values()
    colors4  = [RISK_COLORS[score_to_color_simple(s)] for s in cat_risk.values]
    axes[1,1].barh(cat_risk.index, cat_risk.values, color=colors4,
                   alpha=0.9, edgecolor=WHITE, linewidth=0.3)
    axes[1,1].axvline(x=3.0, color=YELLOW, linestyle="--", alpha=0.4)
    axes[1,1].set_xlabel("Average Risk Score", color=WHITE, fontsize=9)
    axes[1,1].set_title("Average Risk Score by Category",
                        color=YELLOW, fontsize=11, fontweight="bold")
    axes[1,1].tick_params(colors=WHITE, labelsize=8)
    for sp in axes[1,1].spines.values():
        sp.set_edgecolor("#334455")
    for i, v in enumerate(cat_risk.values):
        axes[1,1].text(v + 0.05, i, str(round(v, 1)), va="center",
                       color=WHITE, fontsize=9, fontweight="bold")

    fig.suptitle(
        "PINNACLE FINANCIAL SERVICES  |  VENDOR RISK DASHBOARD  |  ISO 27001 A.5.19",
        fontsize=13, color=YELLOW, fontweight="bold", y=1.01)
    plt.tight_layout(pad=2.5)
    path = os.path.join(OUTPUT_DIR, "charts", "vendor_risk_dashboard.png")
    plt.savefig(path, dpi=150, bbox_inches="tight", facecolor=DARK)
    plt.close()
    print("  Vendor risk dashboard saved")
    return path


def generate_domain_heatmap(df):
    domains = list(RISK_DOMAINS.keys())
    vendors = df["Vendor_Name"].tolist()
    data    = df[["Score_" + d.replace(" ", "_") for d in domains]].values

    fig, ax = plt.subplots(figsize=(14, 8))
    fig.patch.set_facecolor(DARK)
    ax.set_facecolor(PANEL)

    cmap = plt.cm.RdYlGn
    im = ax.imshow(data, cmap=cmap, aspect="auto", vmin=1, vmax=5)

    ax.set_xticks(np.arange(len(domains)))
    ax.set_yticks(np.arange(len(vendors)))
    ax.set_xticklabels(domains, rotation=30, ha="right",
                       color=WHITE, fontsize=8)
    ax.set_yticklabels(vendors, color=WHITE, fontsize=8)

    for i in range(len(vendors)):
        for j in range(len(domains)):
            score = data[i, j]
            color = "black" if score >= 3.5 else "white"
            ax.text(j, i, str(int(score)), ha="center", va="center",
                    fontsize=10, fontweight="bold", color=color)

    cbar = plt.colorbar(im, ax=ax, shrink=0.8)
    cbar.set_label("Score (1=Poor, 5=Excellent)", color=WHITE, fontsize=9)
    cbar.ax.yaxis.set_tick_params(color=WHITE)
    plt.setp(cbar.ax.yaxis.get_ticklabels(), color=WHITE)

    ax.set_title(
        "VENDOR SECURITY DOMAIN HEATMAP  |  All Vendors vs All Domains",
        color=YELLOW, fontsize=12, fontweight="bold", pad=15)
    ax.tick_params(colors=WHITE)
    for sp in ax.spines.values():
        sp.set_edgecolor("#334455")

    plt.tight_layout()
    path = os.path.join(OUTPUT_DIR, "charts", "vendor_domain_heatmap.png")
    plt.savefig(path, dpi=150, bbox_inches="tight", facecolor=DARK)
    plt.close()
    print("  Vendor domain heatmap saved")
    return path


def export_vendor_register(df):
    path = os.path.join(OUTPUT_DIR, "reports", "vendor_risk_register.csv")
    df.to_csv(path, index=False)
    print("  Vendor risk register CSV saved")
    return path


def run():
    print("\n  Running Vendor Risk Scoring...")
    df = get_vendors_df()
    critical = len(df[df["Risk_Rating"] == "Critical Risk"])
    high     = len(df[df["Risk_Rating"] == "High Risk"])
    medium   = len(df[df["Risk_Rating"] == "Medium Risk"])
    low      = len(df[df["Risk_Rating"] == "Low Risk"])
    no_popia = len(df[df["POPIA_Operator_Agreement"] == False])
    print("  " + str(len(df)) + " vendors | Critical: " + str(critical) +
          " | High: " + str(high) + " | Medium: " + str(medium) +
          " | Low: " + str(low))
    print("  Missing POPIA Operator Agreements: " + str(no_popia))
    export_vendor_register(df)
    generate_vendor_dashboard(df)
    generate_domain_heatmap(df)
    return df


if __name__ == "__main__":
    run()