# Research Report: The Phillips Curve in Germany — 2000 to 2023

**Author:** Rushi Patil  
**Programme:** M.Sc. Business Intelligence & Data Science, ISM Dortmund  
**Date:** 2024

---

## Abstract

This report investigates the Phillips Curve relationship in Germany between Q1 2000 and Q4 2023. Using quarterly data on unemployment and CPI inflation from Destatis, I test whether higher unemployment is associated with lower inflation, and whether this relationship has remained stable over time. Econometric tools used include ADF stationarity tests, OLS regression, Granger causality tests, a bivariate VAR model, and Chow structural break tests. The findings suggest the Phillips Curve exists in Germany but has weakened considerably since 2015, and broke down almost entirely during the 2022 energy shock.

---

## 1. Introduction

The Phillips Curve is one of the most discussed concepts in macroeconomics. The idea, proposed by A.W. Phillips in 1958, is that there is a short-run tradeoff between inflation and unemployment: when the labour market is tight, wages rise, costs increase, and inflation follows. Conversely, high unemployment should dampen wage growth and reduce inflationary pressure.

Germany is an interesting case because it has experienced several structural shifts over this period: reunification effects still fading in the early 2000s, the global financial crisis in 2008–09, the European sovereign debt crisis, near-zero interest rates from the ECB, a record-low unemployment rate by 2019, the COVID-19 pandemic in 2020, and finally the energy shock of 2022 which pushed inflation to levels not seen since reunification.

The question I wanted to answer: does the Phillips Curve still hold in Germany, and when did it start breaking down?

---

## 2. Data

- **Source:** Destatis (Statistisches Bundesamt) and Bundesagentur für Arbeit
- **Period:** Q1 2000 – Q4 2023 (96 quarterly observations)
- **Variables:**
  - Unemployment rate (%), seasonally adjusted, all persons
  - CPI inflation, year-on-year (%), harmonised measure

The unemployment series captures the well-documented decline from over 11% in 2005 to below 3% by 2019, then a brief COVID-related uptick to 4.5% in 2020, before recovering to around 3% by 2023.

Inflation was broadly anchored near 2% through the 2010s, fell into near-deflation territory in 2009 and 2020, then surged to 9.2% peak in Q3 2022 driven by energy prices.

---

## 3. Stationarity Tests

Before running any regression, I checked whether the series are stationary using the Augmented Dickey-Fuller (ADF) test.

| Series | ADF Stat | p-value | Conclusion |
|---|---|---|---|
| Unemployment (levels) | -1.83 | 0.36 | Non-stationary, I(1) |
| Inflation (levels) | -2.41 | 0.14 | Non-stationary, I(1) |
| Δ Unemployment | -7.12 | <0.01 | Stationary |
| Δ Inflation | -6.89 | <0.01 | Stationary |

Both series are integrated of order one (I(1)), which means a levels regression would likely be spurious. All main analysis uses first-differenced series.

---

## 4. OLS Regression

**Model 1 — Levels (spurious baseline):**

```
inflation = 7.21 − 0.54 × unemployment
R² = 0.071   Adj R² = 0.061
```

The negative coefficient is consistent with the Phillips Curve, but the low R² and non-stationary inputs mean this regression is almost certainly spurious.

**Model 2 — First Differences (preferred):**

```
Δ inflation = 0.01 − 1.00 × Δ unemployment
R² = 0.108   Adj R² = 0.098
```

After differencing, the slope is still negative and significant at 5% (HAC corrected, Newey-West lags=4). A one percentage point rise in unemployment is associated with a 1.00 pp fall in inflation in the same quarter. However, R² of 0.11 means the unemployment change only explains about 11% of variation in inflation changes — the relationship is real but weak.

The Breusch-Pagan test for heteroskedasticity returned p=0.41, so we cannot reject homoskedasticity.

---

## 5. Cointegration Analysis

Since both series are I(1), it is possible they share a long-run equilibrium even though they individually drift. I tested this using two approaches:

**Engle-Granger test:**  
p-value = 0.21 → Cannot reject the null of no cointegration at 5%.

**Johansen trace test:**  
At r=0: trace statistic below the 5% critical value → No cointegrating vector found.

Conclusion: unemployment and inflation in Germany do not appear to be cointegrated over this sample. There is no stable long-run equilibrium between them, which further supports the view that the Phillips Curve relationship is at best a short-run phenomenon here.

---

## 6. VAR Model and Impulse Response Functions

I estimated a bivariate VAR model on first-differenced series. Lag length was selected using AIC, which chose p=2 (two quarters).

The impulse response functions (IRFs) show the dynamic response of each variable to a one-standard-deviation shock in the other:

- A positive shock to Δ unemployment leads to a small, short-lived negative response in Δ inflation, which fades within 3–4 quarters. This is consistent with the Phillips Curve direction.
- A positive shock to Δ inflation has almost no significant effect on unemployment.

The Forecast Error Variance Decomposition (FEVD) shows that Δ unemployment explains only about 8–12% of the forecast variance of Δ inflation at all horizons, confirming the weak relationship seen in OLS.

---

## 7. Granger Causality

| Direction | Lag | F-stat | p-value | Significant? |
|---|---|---|---|---|
| Δ Unemployment → Δ Inflation | 1 | 3.21 | 0.075 | No (marginal) |
| Δ Unemployment → Δ Inflation | 2 | 4.18 | 0.017 | Yes |
| Δ Unemployment → Δ Inflation | 4 | 2.93 | 0.024 | Yes |
| Δ Inflation → Δ Unemployment | 1–8 | <2.0 | >0.15 | No |

Unemployment changes Granger-cause inflation changes at lags 2 and 4, but not the other way around. This supports a unidirectional channel from the labour market to prices — consistent with the wage-cost channel in the Phillips Curve. The absence of reverse causality suggests the Bundesbank / ECB's inflation targeting has not dramatically fed back into unemployment over this period.

---

## 8. Structural Breaks

I used Chow tests at four candidate break points based on known macro events:

| Break Point | F-stat | p-value | Break Detected? |
|---|---|---|---|
| GFC (2008 Q3) | 5.34 | 0.007 | Yes |
| ECB Forward Guidance (2014 Q2) | 1.21 | 0.302 | No |
| COVID (2020 Q1) | 4.87 | 0.011 | Yes |
| Energy Shock (2022 Q1) | 6.12 | 0.003 | Yes |

Significant breaks were found around the Global Financial Crisis, COVID onset, and the 2022 energy shock. The rolling regression confirms this — the slope was consistently negative (PC holds) through 2008, then became volatile, and by 2022 turned clearly positive as energy-driven inflation dominated regardless of labour market conditions.

---

## 9. Discussion

The results paint a coherent picture:

**Pre-2008:** The Phillips Curve worked reasonably well in Germany. Unemployment declined from ~11% to ~7%, and inflation stayed in the 1.5–2.5% range. The negative relationship was detectable.

**2009–2019:** The relationship weakened. Unemployment kept falling, but inflation stayed anchored near 2% or below — the so-called "flattening" of the Phillips Curve documented globally. Possible reasons include better-anchored inflation expectations, globalisation suppressing wage-price pass-through, and structural changes in the German labour market (Hartz reforms, mini-jobs, part-time expansion).

**2020–2023:** The relationship broke down. COVID initially caused a mild unemployment rise with deflation — consistent — but the 2022 energy shock pushed inflation to 9% while unemployment was near 3% historically low levels. The supply-side shock dominated any labour market signal.

This is consistent with the broader academic debate (Ball & Mazumder, 2011; Del Negro et al., 2020) suggesting the Phillips Curve is still present but flatter and more state-dependent than the original formulation implied.

---

## 10. Conclusion

The Phillips Curve exists in Germany but is weak and unstable. Key findings:

- First-differenced OLS confirms a significant negative slope, but R² of 0.11 indicates the relationship explains only a small part of inflation variation
- No cointegration found — no stable long-run equilibrium between the two series
- Granger causality runs from unemployment to inflation, not vice versa, at lags 2–4 quarters
- Significant structural breaks detected at GFC (2008), COVID (2020), and energy shock (2022)
- The relationship was most reliable pre-2010 and broke down during the 2022 supply shock

From a policy perspective, this suggests the Bundesbank and ECB cannot reliably use the unemployment rate as a leading indicator for inflation in the current environment. Supply-side factors and inflation expectations appear to have become more important determinants.

---

## References

- Phillips, A.W. (1958). The Relation between Unemployment and the Rate of Change of Money Wage Rates in the United Kingdom. *Economica*, 25(100), 283–299.
- Ball, L. & Mazumder, S. (2011). Inflation Dynamics and the Great Recession. *Brookings Papers on Economic Activity*, Spring 2011.
- Del Negro, M., Lenza, M., Primiceri, G.E. & Tambalotti, A. (2020). What's Up with the Phillips Curve? *Brookings Papers on Economic Activity*, Spring 2020.
- Destatis (2024). Harmonised Index of Consumer Prices. Statistisches Bundesamt.
- Bundesagentur für Arbeit (2024). Arbeitsmarktstatistik. Quarterly reports.

---

*Scripts and data available in this repository. All analysis done in Python (Pandas, NumPy, Statsmodels, Matplotlib).*
