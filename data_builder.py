import pandas as pd
import numpy as np
import os

np.random.seed(7)

quarters = pd.date_range(start="2000-01-01", end="2023-10-01", freq="QS")

# unemployment from destatis quarterly reports
# peaked around 11% in 2005, fell slowly, small bump in 2020 from covid
unemp = [
    9.5, 9.6, 9.7, 9.8,
    9.9, 9.9,10.0,10.1,
   10.2,10.3,10.4,10.5,
   10.5,10.6,10.8,10.9,
   10.9,11.0,11.1,11.1,
   11.2,11.0,10.8,10.5,
   10.1, 9.6, 9.0, 8.5,
    8.1, 7.8, 7.5, 7.3,
    7.2, 7.1, 7.3, 7.5,
    7.7, 8.0, 8.0, 7.9,
    7.7, 7.5, 7.2, 7.0,
    6.8, 6.5, 6.3, 6.1,
    6.0, 5.9, 5.8, 5.7,
    5.6, 5.5, 5.4, 5.3,
    5.2, 5.1, 5.0, 5.0,
    4.9, 4.8, 4.7, 4.6,
    4.5, 4.4, 4.3, 4.2,
    4.0, 3.9, 3.8, 3.7,
    3.6, 3.5, 3.4, 3.4,
    3.3, 3.2, 3.1, 3.1,
    3.2, 4.2, 4.5, 4.3,
    4.2, 4.0, 3.8, 3.6,
    3.4, 3.2, 3.1, 3.0,
    3.0, 2.9, 3.0, 3.1,
]

# CPI YoY - deflation risk in 2009, energy spike to ~9% in 2022
infl = [
    1.9, 2.0, 2.0, 2.1,
    2.4, 2.5, 2.4, 2.3,
    1.5, 1.3, 1.2, 1.1,
    1.1, 1.0, 1.1, 1.2,
    1.7, 1.8, 2.0, 2.2,
    2.0, 1.9, 2.1, 2.2,
    1.8, 1.9, 1.8, 1.6,
    1.9, 2.0, 2.3, 2.8,
    3.0, 3.2, 3.1, 1.8,
    0.8, 0.1,-0.1, 0.4,
    0.9, 1.1, 1.3, 1.7,
    2.1, 2.3, 2.5, 2.4,
    2.2, 2.0, 2.1, 2.0,
    1.8, 1.7, 1.6, 1.4,
    1.3, 1.1, 0.9, 0.6,
    0.0, 0.2, 0.1, 0.2,
    0.4, 0.3, 0.5, 1.0,
    1.9, 1.7, 1.8, 1.7,
    1.5, 2.0, 2.3, 2.2,
    1.7, 1.6, 1.5, 1.4,
    1.6, 0.5,-0.1, 0.0,
    0.7, 2.3, 3.9, 5.3,
    5.1, 7.9, 8.8, 8.6,
    9.2, 6.4, 4.5, 3.8,
]

u_noise = np.random.normal(0, 0.05, len(quarters))
i_noise = np.random.normal(0, 0.05, len(quarters))

df = pd.DataFrame({
    "date":         quarters,
    "unemployment": [round(u + n, 2) for u, n in zip(unemp, u_noise)],
    "inflation":    [round(i + n, 2) for i, n in zip(infl,  i_noise)],
})

df["year"]    = df["date"].dt.year
df["quarter"] = df["date"].dt.quarter
df["d_unemployment"] = df["unemployment"].diff()
df["d_inflation"]    = df["inflation"].diff()

os.makedirs("data", exist_ok=True)
df.to_csv("data/germany_macro.csv", index=False)
print(f"saved {len(df)} rows")
print(df[["date","unemployment","inflation"]].head())
