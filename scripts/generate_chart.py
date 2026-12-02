import os
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

BASE_DIR = r"C:\Users\SUNNY\.gemini\antigravity\scratch\sampada-anaemia-survey"
CSV_PATH = os.path.join(BASE_DIR, "data", "processed", "sampada_women_state_data.csv")
OUT_PNG = os.path.join(BASE_DIR, "outputs", "sampada_women_state_chart.png")

df = pd.read_csv(CSV_PATH)

india_row = df[df["State/UT"] == "India"].iloc[0]
india_prev = float(india_row["Prevalence_percent"])
india_ci_l = float(india_row["CI_lower"])
india_ci_u = float(india_row["CI_upper"])

states_df = df[df["State/UT"] != "India"].copy()
states_df = states_df.sort_values(by=["Prevalence_percent", "State/UT"], ascending=[False, True]).reset_index(drop=True)

y_pos = range(len(states_df))
prevs = states_df["Prevalence_percent"].values
err_low = prevs - states_df["CI_lower"].values
err_high = states_df["CI_upper"].values - prevs

is_tn = states_df["State/UT"] == "Tamil Nadu"
colors = ["#C0392B" if tn else "#5D8AA8" for tn in is_tn]

plt.rcParams["font.sans-serif"] = "DejaVu Sans"
fig, ax = plt.subplots(figsize=(12.5, 13.5), dpi=300)

bars = ax.barh(
    y_pos,
    prevs,
    xerr=[err_low, err_high],
    color=colors,
    edgecolor="none",
    height=0.72,
    alpha=0.92,
    error_kw=dict(ecolor="#2C3E50", elinewidth=1.0, capsize=2.5, capthick=0.9, alpha=0.8),
    zorder=3,
)

ax.invert_yaxis()

# National reference line
ax.axvline(
    india_prev,
    color="#1A252F",
    linestyle="--",
    linewidth=1.6,
    zorder=4,
)

# Shaded 95% CI band for India
ax.axvspan(india_ci_l, india_ci_u, color="#1A252F", alpha=0.07, zorder=1)

# Annotate India reference line in clean space near bottom right
ax.annotate(
    f"India National Average: {india_prev:.1f}%\n(95% CI: {india_ci_l:.1f}–{india_ci_u:.1f}%)",
    xy=(india_prev, len(states_df) - 1.2),
    xytext=(india_prev + 12.5, len(states_df) - 2.3),
    fontsize=9.5,
    fontweight="bold",
    color="#1A252F",
    bbox=dict(boxstyle="round,pad=0.45", facecolor="#F8F9FA", edgecolor="#1A252F", linewidth=1.0),
    arrowprops=dict(arrowstyle="->", color="#1A252F", lw=1.2, connectionstyle="arc3,rad=-0.15"),
    zorder=5,
)

# Value labels just to the right of the upper 95% CI whisker
for idx, row in states_df.iterrows():
    label_x = row["CI_upper"] + 1.0
    is_tamil_nadu = row["State/UT"] == "Tamil Nadu"
    ax.text(
        label_x,
        idx,
        f"{row['Prevalence_percent']:.1f}%",
        va="center",
        ha="left",
        fontsize=8.6 if not is_tamil_nadu else 9.2,
        fontweight="bold" if is_tamil_nadu else "normal",
        color="#922B21" if is_tamil_nadu else "#2C3E50",
        bbox=dict(facecolor="white", edgecolor="none", pad=0.6, alpha=0.85),
        zorder=6,
    )

ax.set_yticks(list(y_pos))
ax.set_yticklabels(states_df["State/UT"], fontsize=9.2)
for tick_label in ax.get_yticklabels():
    if tick_label.get_text() == "Tamil Nadu":
        tick_label.set_fontweight("bold")
        tick_label.set_color("#922B21")

ax.set_xlim(0, 102)
ax.set_xticks([0, 20, 40, 60, 80, 100])
ax.set_xticklabels(["0%", "20%", "40%", "60%", "80%", "100%"], fontsize=9.5)
ax.set_xlabel("Anaemia Prevalence (%) with 95% Confidence Intervals", fontsize=10.5, fontweight="bold", labelpad=8)

ax.xaxis.grid(True, linestyle=":", alpha=0.55, color="#BDC3C7", zorder=0)
ax.set_axisbelow(True)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_color("#7F8C8D")
ax.spines["bottom"].set_color("#7F8C8D")

# Title and subtitle
fig.text(
    0.04,
    0.965,
    "Anaemia Prevalence Among Women of Reproductive Age by State/UT — SAMPADA 2023–25",
    fontsize=14,
    fontweight="bold",
    color="#1A252F",
)
fig.text(
    0.04,
    0.942,
    "Population: Non-pregnant, non-lactating (NPNL) women aged 15–49 years | Defined using WHO (2024) haemoglobin cut-offs",
    fontsize=10,
    color="#4A5568",
)

# Legend
tn_patch = mpatches.Patch(color="#C0392B", label="Tamil Nadu (52.8%, 95% CI: 47.9–57.6%)")
other_patch = mpatches.Patch(color="#5D8AA8", label="Other States / UTs")
india_line = plt.Line2D([0], [0], color="#1A252F", linestyle="--", linewidth=1.6, label="India National Figure (55.9%; not ranked as a state)")
ax.legend(
    handles=[tn_patch, other_patch, india_line],
    loc="upper right",
    bbox_to_anchor=(1.0, 1.032),
    frameon=True,
    facecolor="white",
    edgecolor="#CBD5E0",
    fontsize=8.8,
    ncol=1,
)

# Source footer
fig.text(
    0.04,
    0.012,
    "Source: ICMR–National Institute of Nutrition, SAMPADA 2023–25 Fact Sheet (Annexure pp. 13–16; PDF pp. 15–18). "
    "Note: Manipur is not listed in the SAMPADA annexure table. Error bars represent 95% CIs.",
    fontsize=8.2,
    color="#5D6D7E",
)

plt.subplots_adjust(left=0.24, right=0.96, top=0.90, bottom=0.06)
plt.savefig(OUT_PNG, dpi=300)
plt.close()
print("Saved chart to:", OUT_PNG)
