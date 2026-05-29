Demo: Prophet as an Auto-Tuned Classical Model

Prophet uses a different approach from ARIMA. Rather than specifying AR and MA orders, you supply the data and Prophet decomposes the forecast into trend, seasonality, and regressors automatically. This gives less manual control but provides sensible defaults for most business problems.

Prophet requires a DataFrame with columns ds and y instead of a DatetimeIndex. Regressors are added as separate columns. Temperature is included as an additional regressor.

The model is fit with yearly seasonality enabled and weekly and daily seasonality disabled because the data are monthly. One call to .fit() completes the estimation.

Prophet produces a component plot that decomposes the forecast into constituent parts. The trend component shows the long-run direction. The yearly seasonality component shows the annual cycle. The temperature effect shows how demand responds to temperature independently of the seasonal pattern.

When compared to the non-seasonal ARIMA fit, Prophet captures the seasonal shape that ARIMA misses. The ARIMA projection is approximately flat because it lacks a seasonal component, while Prophet's forecast reproduces the summer and winter peaks.

ARIMA offers full control over parameters. You can run Ljung-Box tests, check normality, and compare AIC. Prophet provides sensible defaults and component plots with less transparency into the underlying mathematics. For a rapid business forecast Prophet is often appropriate. For situations requiring detailed justification of every modeling decision, ARIMA provides more diagnostic material.
