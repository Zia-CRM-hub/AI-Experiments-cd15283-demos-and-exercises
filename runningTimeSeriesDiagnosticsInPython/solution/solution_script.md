Solution: Running Time-Series Diagnostics in Python

Before deploying a model, its errors must be checked for remaining structure and for normality. Residuals that are not random indicate the model is missing something. Residuals that are not normal mean the confidence intervals are approximate rather than exact. Diagnostics distinguish models that perform well on aggregate statistics from models that are actually reliable.

ARIMA(2,1,1) and SARIMAX(1,1,1)(1,1,1,12) with temperature are fit on the same electricity demand data. Both converge and both produce forecasts. The analysis continues from there.

For each model, the residuals are examined with three tests. The Ljung-Box test at lag 12 checks whether autocorrelation remains in the first twelve lags. A p-value above 0.05 means the residuals are consistent with white noise. A p-value below 0.05 means the model failed to capture some structure. The normality test checks whether the residuals follow a normal distribution. If they do not, the stated 95 percent prediction interval is approximate. AIC and BIC determine whether the extra parameters in SARIMAX are justified by the improvement in fit.

ARIMA fails the Ljung-Box test because the annual cycle remains in the residuals. The model has no seasonal component, so the summer and winter peaks persist as predictable structure. SARIMAX passes because the seasonal terms absorbed that cycle. SARIMAX also wins on AIC and BIC, confirming the additional parameters were worthwhile.

The residual ACF plot makes the same point visually. ARIMA shows a spike at lag twelve that exceeds the confidence band. That spike is the unmodeled annual cycle. SARIMAX shows no such spike.
