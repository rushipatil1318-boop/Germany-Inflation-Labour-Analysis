import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import warnings
warnings.filterwarnings("ignore")

df   = pd.read_csv("data/germany_macro.csv", parse_dates=["date"])
df_d = df.dropna(subset=["d_inflation","d_unemployment"]).copy()

try:
    from statsmodels.tsa.stattools import grangercausalitytests
except ImportError:
    print("need statsmodels")
    exit()

data = df_d[["d_inflation","d_unemployment"]].dropna()
max_lag = 8

print("Granger causality — H0: X does NOT cause Y\n")

def run_gc(data, col_effect, col_cause, label):
    res = grangercausalitytests(data[[col_effect, col_cause]], maxlag=max_lag, verbose=False)
    print(f"{label}")
    for lag, r in res.items():
        f, p = r[0]["ssr_ftest"][0], r[0]["ssr_ftest"][1]
        sig  = "*" if p < 0.05 else ""
        print(f"  lag={lag}  F={f:.3f}  p={p:.4f} {sig}")
    return res

r1 = run_gc(data, "d_inflation",    "d_unemployment", "d_unemployment → d_inflation")
print()
r2 = run_gc(data, "d_unemployment", "d_inflation",    "d_inflation → d_unemployment")

lags   = list(range(1, max_lag+1))
pvals1 = [r1[l][0]["ssr_ftest"][1] for l in lags]
pvals2 = [r2[l][0]["ssr_ftest"][1] for l in lags]

fig, axes = plt.subplots(1, 2, figsize=(13, 5))
fig.suptitle("Granger Causality p-values by Lag", fontsize=12, fontweight="bold")

for ax, pv, title in zip(axes,
                          [pvals1, pvals2],
                          ["d_unemployment → d_inflation",
                           "d_inflation → d_unemployment"]):
    colors = ["#C62828" if p < 0.05 else "#90CAF9" for p in pv]
    ax.bar(lags, pv, color=colors, edgecolor="white")
    ax.axhline(0.05, color="black", linestyle="--", linewidth=1.3, label="5%")
    ax.set_xlabel("lag (quarters)")
    ax.set_ylabel("p-value")
    ax.set_title(title, fontsize=10)
    ax.set_xticks(lags)
    ax.set_ylim(0, 1)
    ax.legend(fontsize=9)
    for i, p in enumerate(pv):
        ax.text(lags[i], p + 0.02, f"{p:.2f}", ha="center", fontsize=8,
                color="#C62828" if p < 0.05 else "#555")

plt.tight_layout()
plt.savefig("outputs/07_granger_causality.png", bbox_inches="tight", dpi=150)
plt.close()
print("\nsaved: outputs/07_granger_causality.png")
