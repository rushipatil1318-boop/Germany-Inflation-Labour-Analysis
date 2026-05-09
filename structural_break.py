import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import warnings
warnings.filterwarnings("ignore")

df   = pd.read_csv("data/germany_macro.csv", parse_dates=["date"])
df_d = df.dropna(subset=["d_inflation","d_unemployment"]).reset_index(drop=True)

breaks = {
    "GFC 2008 Q3":        pd.Timestamp("2008-07-01"),
    "ECB guidance 2014":  pd.Timestamp("2014-04-01"),
    "COVID 2020 Q1":      pd.Timestamp("2020-01-01"),
    "Energy shock 2022":  pd.Timestamp("2022-01-01"),
}

def chow(df, bdate, y_col, x_col):
    d1 = df[df["date"] <  bdate]
    d2 = df[df["date"] >= bdate]
    if len(d1) < 10 or len(d2) < 10:
        return np.nan, np.nan

    def ssr(d):
        X = np.column_stack([np.ones(len(d)), d[x_col]])
        y = d[y_col].values
        b = np.linalg.lstsq(X, y, rcond=None)[0]
        return np.sum((y - X@b)**2), len(d)

    ss_p, n = ssr(df)
    ss1, n1 = ssr(d1)
    ss2, n2 = ssr(d2)
    k = 2
    F = ((ss_p - ss1 - ss2) / k) / ((ss1 + ss2) / (n - 2*k))
    from scipy import stats
    return F, 1 - stats.f.cdf(F, k, n - 2*k)

print("Chow tests:")
chow_res = {}
for label, bdate in breaks.items():
    F, p = chow(df_d, bdate, "d_inflation", "d_unemployment")
    sig  = "  *" if p < 0.05 else ""
    print(f"  {label:<22}  F={F:.3f}  p={p:.4f}{sig}")
    chow_res[label] = p

window = 20
slopes, rdates = [], []
for i in range(window, len(df_d)+1):
    chunk = df_d.iloc[i-window:i]
    X = np.column_stack([np.ones(window), chunk["d_unemployment"].values])
    y = chunk["d_inflation"].values
    b = np.linalg.lstsq(X, y, rcond=None)[0]
    slopes.append(b[1])
    rdates.append(chunk["date"].iloc[-1])

fig, axes = plt.subplots(3, 1, figsize=(13, 13))
fig.suptitle("Structural Break Analysis — German Phillips Curve", fontsize=13, fontweight="bold")

ax = axes[0]
ax.plot(df["date"], df["unemployment"], color="#1565C0", linewidth=1.5, label="Unemployment")
ax2 = ax.twinx()
ax2.plot(df["date"], df["inflation"], color="#C62828", linewidth=1.5, alpha=0.8, label="Inflation")
for label, bdate in breaks.items():
    ax.axvline(bdate, color="gray", linestyle="--", linewidth=1, alpha=0.7)
    ax.text(bdate, 10.5, label.split(" ")[0], fontsize=7.5, rotation=90,
            ha="right", va="top", color="gray")
ax.set_ylabel("Unemployment %", color="#1565C0")
ax2.set_ylabel("Inflation %", color="#C62828")
ax.set_title("Series with candidate break points")
l1, lb1 = ax.get_legend_handles_labels()
l2, lb2 = ax2.get_legend_handles_labels()
ax.legend(l1+l2, lb1+lb2, fontsize=9)

ax = axes[1]
ax.plot(rdates, slopes, color="#1565C0", linewidth=2)
ax.axhline(0, color="black", linestyle="--", linewidth=0.9)
ax.fill_between(rdates, slopes, 0, where=[s < 0 for s in slopes],
                alpha=0.15, color="#1565C0", label="PC holds")
ax.fill_between(rdates, slopes, 0, where=[s >= 0 for s in slopes],
                alpha=0.15, color="#C62828", label="PC breaks")
for bdate in breaks.values():
    if rdates[0] <= bdate <= rdates[-1]:
        ax.axvline(bdate, color="gray", linestyle="--", linewidth=0.9, alpha=0.6)
ax.set_ylabel("rolling slope")
ax.set_title("20-quarter rolling OLS slope")
ax.legend(fontsize=9)

ax = axes[2]
labels = list(chow_res.keys())
pvals  = list(chow_res.values())
cols   = ["#C62828" if p < 0.05 else "#90CAF9" for p in pvals]
bars   = ax.bar(labels, pvals, color=cols, edgecolor="white")
ax.axhline(0.05, color="black", linestyle="--", linewidth=1.3, label="5%")
ax.set_ylabel("p-value")
ax.set_title("Chow test p-values")
ax.set_xticklabels(labels, rotation=15, ha="right")
ax.legend(fontsize=9)
for bar, p in zip(bars, pvals):
    ax.text(bar.get_x() + bar.get_width()/2, p + 0.01,
            f"{p:.3f}", ha="center", fontsize=9,
            color="#C62828" if p < 0.05 else "#333")

plt.tight_layout()
plt.savefig("outputs/08_structural_breaks.png", bbox_inches="tight", dpi=150)
plt.close()
print("saved: outputs/08_structural_breaks.png")
