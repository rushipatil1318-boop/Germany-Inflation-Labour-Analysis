import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import warnings
warnings.filterwarnings("ignore")

df = pd.read_csv("data/germany_macro.csv", parse_dates=["date"])
df_d = df.dropna(subset=["d_inflation","d_unemployment"]).reset_index(drop=True)

window = 20
slopes, r2s, dates = [], [], []

for i in range(window, len(df_d)+1):
    chunk = df_d.iloc[i-window:i]
    X = np.column_stack([np.ones(window), chunk["d_unemployment"].values])
    y = chunk["d_inflation"].values
    b    = np.linalg.lstsq(X, y, rcond=None)[0]
    yhat = X @ b
    ss_r = np.sum((y - yhat)**2)
    ss_t = np.sum((y - y.mean())**2)
    slopes.append(b[1])
    r2s.append(1 - ss_r/ss_t if ss_t > 0 else 0)
    dates.append(chunk["date"].iloc[-1])

neg = sum(1 for s in slopes if s < 0)
print(f"window: {window}q  |  slope<0 (PC holds): {neg}/{len(slopes)}")
print(f"mean slope: {np.mean(slopes):.4f}   range: {min(slopes):.3f} to {max(slopes):.3f}")

fig, axes = plt.subplots(2, 1, figsize=(12, 8), sharex=True)
fig.suptitle("Rolling Phillips Curve — Germany", fontsize=12, fontweight="bold")

axes[0].plot(dates, slopes, color="#1565C0", linewidth=1.8)
axes[0].axhline(0, color="black", linewidth=0.8, linestyle="--")
axes[0].fill_between(dates, slopes, 0,
                     where=[s < 0 for s in slopes],
                     alpha=0.15, color="#1565C0", label="PC holds")
axes[0].fill_between(dates, slopes, 0,
                     where=[s >= 0 for s in slopes],
                     alpha=0.15, color="#C62828", label="PC breaks")
axes[0].set_ylabel("slope")
axes[0].legend(fontsize=9)
axes[0].set_title("20-quarter rolling OLS slope")

axes[1].plot(dates, r2s, color="#2E7D32", linewidth=1.8)
axes[1].axhline(0.1, color="gray", linewidth=0.7, linestyle="--")
axes[1].set_ylabel("R²")
axes[1].set_xlabel("date")
axes[1].set_title("rolling R²")

plt.tight_layout()
plt.savefig("outputs/04_rolling_regression.png", bbox_inches="tight", dpi=150)
plt.close()
print("saved: outputs/04_rolling_regression.png")
