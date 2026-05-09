import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import warnings
warnings.filterwarnings("ignore")

df = pd.read_csv("data/germany_macro.csv", parse_dates=["date"])

try:
    from statsmodels.tsa.stattools import adfuller
    has_sm = True
except ImportError:
    has_sm = False

def adf(series, label):
    if not has_sm:
        return
    r = adfuller(series.dropna(), autolag="AIC")
    star = "*" if r[1] < 0.05 else ""
    print(f"  {label}: stat={r[0]:.3f}  p={r[1]:.4f}{star}  crit5%={r[4]['5%']:.3f}")

print("ADF tests")
adf(df["unemployment"],            "unemployment (levels)  ")
adf(df["inflation"],               "inflation (levels)     ")
adf(df["d_unemployment"].dropna(), "d_unemployment         ")
adf(df["d_inflation"].dropna(),    "d_inflation            ")

fig, axes = plt.subplots(2, 2, figsize=(13, 8))
fig.suptitle("Germany — Levels vs First Differences", fontsize=12, fontweight="bold")

axes[0,0].plot(df["date"], df["unemployment"], color="#1565C0", linewidth=1.5)
axes[0,0].set_title("Unemployment (%)")
axes[0,0].axvspan(pd.Timestamp("2020-01-01"), pd.Timestamp("2021-01-01"),
                  alpha=0.12, color="red", label="COVID")
axes[0,0].legend(fontsize=8)

axes[0,1].plot(df["date"], df["inflation"], color="#C62828", linewidth=1.5)
axes[0,1].axhline(0, color="black", linewidth=0.6, linestyle="--")
axes[0,1].set_title("CPI Inflation YoY (%)")
axes[0,1].axvspan(pd.Timestamp("2022-01-01"), pd.Timestamp("2022-10-01"),
                  alpha=0.12, color="orange", label="energy shock")
axes[0,1].legend(fontsize=8)

axes[1,0].plot(df["date"], df["d_unemployment"], color="#1565C0", linewidth=1.3)
axes[1,0].axhline(0, color="black", linewidth=0.6, linestyle="--")
axes[1,0].set_title("d(Unemployment)")

axes[1,1].plot(df["date"], df["d_inflation"], color="#C62828", linewidth=1.3)
axes[1,1].axhline(0, color="black", linewidth=0.6, linestyle="--")
axes[1,1].set_title("d(Inflation)")

plt.tight_layout()
plt.savefig("outputs/01_stationarity.png", bbox_inches="tight", dpi=150)
plt.close()
print("saved: outputs/01_stationarity.png")
