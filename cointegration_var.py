import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import warnings
warnings.filterwarnings("ignore")

df = pd.read_csv("data/germany_macro.csv", parse_dates=["date"])
df = df.dropna(subset=["unemployment","inflation"]).reset_index(drop=True)

try:
    from statsmodels.tsa.stattools import coint, adfuller
    from statsmodels.tsa.vector_ar.var_model import VAR
    from statsmodels.tsa.vector_ar.vecm import coint_johansen
    from statsmodels.regression.linear_model import OLS
    from statsmodels.tools import add_constant
except ImportError:
    print("need statsmodels: pip install statsmodels")
    exit()

eg_stat, eg_pval, _ = coint(df["unemployment"], df["inflation"])
print(f"Engle-Granger: stat={eg_stat:.4f}  p={eg_pval:.4f}")
print("  => cointegrated" if eg_pval < 0.05 else "  => not cointegrated at 5%")

jres = coint_johansen(df[["unemployment","inflation"]].values, det_order=0, k_ar_diff=2)
print("\nJohansen trace test:")
for r in range(2):
    reject = jres.lr1[r] > jres.cvt[r,1]
    print(f"  r<={r}: trace={jres.lr1[r]:.3f}  crit5%={jres.cvt[r,1]:.3f}  "
          f"{'reject' if reject else 'fail to reject'}")

# get the long-run cointegrating vector anyway
res_lr    = OLS(df["inflation"], add_constant(df["unemployment"])).fit()
ecm_resid = res_lr.resid
adf_ecm   = adfuller(ecm_resid)
print(f"\nlong-run: infl = {res_lr.params[0]:.4f} + {res_lr.params[1]:.4f}*unemp")
print(f"ADF on residuals: stat={adf_ecm[0]:.4f}  p={adf_ecm[1]:.4f}")

df_d = df[["d_inflation","d_unemployment"]].dropna().copy()
df_d.columns = ["d_infl","d_unemp"]

var_m   = VAR(df_d)
lag_sel = var_m.select_order(maxlags=8)
p       = lag_sel.aic
print(f"\nVAR lag (AIC): p={p}")

res_var = var_m.fit(p)
print(res_var.summary())

irf = res_var.irf(12)
fig, axes = plt.subplots(2, 2, figsize=(13, 9))
fig.suptitle("VAR Impulse Response Functions — Germany", fontsize=12, fontweight="bold")

var_labels = ["Δ Inflation","Δ Unemployment"]
periods    = range(13)

for i in range(2):
    for j in range(2):
        ax       = axes[i][j]
        irf_vals = irf.irs[:, i, j]
        se       = irf.stderr(orth=False)[:, i, j]
        ax.plot(periods, irf_vals, color="#1565C0", linewidth=2)
        ax.fill_between(periods,
                        irf_vals - 1.96*se,
                        irf_vals + 1.96*se,
                        alpha=0.15, color="#1565C0")
        ax.axhline(0, color="black", linewidth=0.8, linestyle="--")
        ax.set_title(f"Shock: {var_labels[i]}  →  {var_labels[j]}", fontsize=10)
        ax.set_xlabel("quarters")

plt.tight_layout()
plt.savefig("outputs/05_var_irf.png", bbox_inches="tight", dpi=150)
plt.close()

fevd = res_var.fevd(12)
fig, axes = plt.subplots(1, 2, figsize=(13, 5))
fig.suptitle("Forecast Error Variance Decomposition", fontsize=12, fontweight="bold")

for j, (ax, vlab) in enumerate(zip(axes, var_labels)):
    shares = fevd.decomp[:, j, :]
    ax.stackplot(range(13), shares.T,
                 labels=var_labels,
                 colors=["#1565C0","#C62828"], alpha=0.8)
    ax.set_title(f"Variance of: {vlab}")
    ax.set_xlabel("quarters")
    ax.legend(loc="lower right", fontsize=9)

plt.tight_layout()
plt.savefig("outputs/06_fevd.png", bbox_inches="tight", dpi=150)
plt.close()
print("plots saved: 05_var_irf.png, 06_fevd.png")
