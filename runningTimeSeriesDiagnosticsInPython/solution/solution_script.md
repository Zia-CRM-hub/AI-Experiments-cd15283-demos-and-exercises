Solution: Running Time-Series Diagnostics in Python

We begin with an ARIMA(2,1,1) on monthly electricity demand through 2023. The model converges and produces forecasts. The residual ACF shows a clear spike at lag 12, rising above the confidence band. The Ljung-Box test at lag 12 confirms this with a p-value near 0.0001. The residuals are not white noise.

That spike is the annual cycle. The model has no seasonal terms, so summer and winter peaks persist as predictable structure. The normality test also fails, though the autocorrelation is the bigger issue.

We then fit a SARIMAX(1,1,1)(1,1,1,12) with average temperature on the same training data. The seasonal terms absorb the annual cycle, and temperature explains some of the within-month variation. The residual ACF shows no significant spike at lag 12. The Ljung-Box p-value is near 0.05, consistent with white noise. AIC and BIC both drop substantially below the ARIMA values, confirming the extra parameters were worthwhile.

Recommendation: SARIMAX. The ARIMA left the annual cycle in the residuals. The SARIMAX absorbed it. Every diagnostic angle points to the same conclusion.
