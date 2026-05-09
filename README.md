# German Inflation and Labour Market Analysis

A quantitative investigation of the Phillips Curve relationship in Germany from 2000 to 2023, using quarterly macro data from Destatis. The project applies standard time series econometrics — stationarity tests, OLS regression, Granger causality, VAR modelling, and structural break detection — to ask whether unemployment reliably predicts inflation in Germany, and whether that relationship has changed over time.

## Motivation

I was reading about the 2022 energy shock where German inflation hit 9.2% while unemployment sat near historic lows — a clear contradiction of the classic Phillips Curve. I wanted to test whether this was a one-off anomaly or evidence of a deeper structural break in the relationship.

## Data

| Variable | Source | Period | Frequency |
|---|---|---|---|
| Unemployment rate | Bundesagentur für Arbeit / Destatis | 2000–2023 | Quarterly |
| CPI inflation (YoY) | Destatis | 2000–2023 | Quarterly |

96 quarterly observations. Both series are I(1) — non-stationary in levels, stationary in first differences.

## Analysis Pipeline

```
data_builder.py          builds quarterly dataset
stationarity_tests.py    ADF tests, levels vs. differences plots
regression_analysis.py   OLS (levels + first diff), HAC std errors, diagnostics
rolling_regression.py    20-quarter rolling OLS to track time-varying slope
cointegration_var.py     Engle-Granger + Johansen tests, VAR(2), IRF, FEVD
granger_causality.py     Granger causality both directions, lags 1–8
structural_break.py      Chow tests at GFC / COVID / energy shock, CUSUM
```

## Key Results

**OLS (first differences):** Slope = -1.00, R² = 0.11. Negative and significant, but weak explanatory power.

**Cointegration:** No cointegrating vector found (Engle-Granger p=0.21, Johansen confirms). No stable long-run equilibrium.

**Granger Causality:** Unemployment Granger-causes inflation at lags 2 and 4 quarters. Reverse causality not found.

**Structural Breaks:**

| Break | p-value | Detected? |
|---|---|---|
| GFC 2008 | 0.007 | Yes |
| ECB Guidance 2014 | 0.302 | No |
| COVID 2020 | 0.011 | Yes |
| Energy Shock 2022 | 0.003 | Yes |

Rolling regression shows the slope was consistently negative before 2010, became volatile after 2015, and turned positive during the 2022 energy shock. Full analysis in `report.md`.

## Output Plots

| File | Content |
|---|---|
| `01_stationarity.png` | Levels and first differences |
| `02_phillips_curve.png` | Scatter: levels vs. differenced OLS |
| `03_diagnostics.png` | Residuals over time and histogram |
| `04_rolling_regression.png` | Rolling slope and R² |
| `05_var_irf.png` | VAR impulse response functions |
| `06_fevd.png` | Forecast Error Variance Decomposition |
| `07_granger_causality.png` | Granger p-values by lag |
| `08_structural_breaks.png` | Chow tests + break markers |

## How to Run

```bash
pip install pandas numpy matplotlib statsmodels scipy

python data_builder.py
python stationarity_tests.py
python regression_analysis.py
python rolling_regression.py
python cointegration_var.py
python granger_causality.py
python structural_break.py
```

## Tech Stack

Python 3.10+, Pandas, NumPy, Statsmodels, Matplotlib, SciPy

## Author

Rushi Patil — M.Sc. Business Intelligence & Data Science, ISM Dortmund
