import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import warnings
warnings.filterwarnings("ignore")

df   = pd.read_csv("data/germany_macro.csv", parse_dates=["date"])
df_d = df.dropna(subset=["d_inflation","d_unemployment"]).copy()

def ols(y, X):
    b    = np.linalg.lstsq(X, y, rcond=None)[0]
    yhat = X @ b
    e    = y - yhat
    r2   = 1 - np.sum(e**2) / np.sum((y - y.mean())**2)
    n, k = X.shape
    r2a  = 1 - (1 - r2) * (n-1) / (n-k)
    return b, yhat, e, r2, r2a

X1 = np.column_stack([np.ones(len(df)), df["unemployment"].values])
b1, _, _, r2_1, _ = ols(df["inflation"].values, X1)
print(f"levels:  infl = {b1[0]:.3f} + {b1[1]:.3f}*unemp  R2={r2_1:.3f}  (probably spurious)")

X2 = np.column_stack([np.ones(len(df_d)), df_d["d_unemployment"].values])
b2, yhat2, resid2, r2_2, r2a2 = ols(df_d["d_inflation"].values, X2)
print(f"diffs:   d_infl = {b2[0]:.3f} + {b2[1]:.3f}*d_unemp  R2={r2_2:.3f}  adjR2={r2a2:.3f}")

try:
    import statsmodels.api as sm
    from statsmodels.stats.diagnostic import het_breuschpagan
    m = sm.OLS(df_d["d_inflation"],
               sm.add_constant(df_d["d_unemployment"])).fit(
               cov_type="HAC", cov_kwds={"maxlags": 4})
    bp_s, bp_p, _, _ = het_breuschpagan(m.resid, sm.add_constant(df_d["d_unemployment"]))
    print(f"HAC slope: {m.params[1]:.4f}  p={m.pvalues[1]:.4f}")
    print(f"Breusch-Pagan: stat={bp_s:.3f}  p={bp_p:.3f}")
except ImportError:
    pass

fig, axes = plt.subplots(1, 2, figsize=(13, 5))
fig.suptitle("Phillips Curve — Germany 2000–2023", fontsize=12, fontweight="bold")

axes[0].scatter(df["unemployment"], df["inflation"],
                alpha=0.4, color="#1565C0", s=28, edgecolors="white", linewidths=0.4)
xr = np.linspace(df["unemployment"].min(), df["unemployment"].max(), 100)
axes[0].plot(xr, b1[0] + b1[1]*xr, color="#C62828", linewidth=2,
             label=f"OLS (R²={r2_1:.3f})")
axes[0].set_xlabel("Unemployment %")
axes[0].set_ylabel("Inflation %")
axes[0].set_title("Levels — likely spurious")
axes[0].legend(fontsize=9)

axes[1].scatter(df_d["d_unemployment"], df_d["d_inflation"],
                alpha=0.4, color="#1565C0", s=28, edgecolors="white", linewidths=0.4)
xr2 = np.linspace(df_d["d_unemployment"].min(), df_d["d_unemployment"].max(), 100)
axes[1].plot(xr2, b2[0] + b2[1]*xr2, color="#C62828", linewidth=2,
             label=f"OLS (R²={r2_2:.3f})")
axes[1].axhline(0, color="gray", linewidth=0.5, linestyle="--")
axes[1].axvline(0, color="gray", linewidth=0.5, linestyle="--")
axes[1].set_xlabel("d(Unemployment) pp")
axes[1].set_ylabel("d(Inflation) pp")
axes[1].set_title("First differences — stationary")
axes[1].legend(fontsize=9)

plt.tight_layout()
plt.savefig("outputs/02_phillips_curve.png", bbox_inches="tight", dpi=150)
plt.close()

fig, axes = plt.subplots(1, 2, figsize=(12, 4))
axes[0].plot(df_d["date"].values, resid2, color="#1565C0", linewidth=1.2)
axes[0].axhline(0, color="black", linewidth=0.7, linestyle="--")
axes[0].set_title("Residuals over time")

axes[1].hist(resid2, bins=22, color="#1565C0", edgecolor="white", alpha=0.8)
axes[1].axvline(0, color="#C62828", linestyle="--", linewidth=1.5)
axes[1].set_title("Residual distribution")

plt.suptitle("OLS Diagnostics", fontsize=11)
plt.tight_layout()
plt.savefig("outputs/03_diagnostics.png", bbox_inches="tight", dpi=150)
plt.close()
print("plots saved to outputs/")
