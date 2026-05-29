Demo: Prophet as an Auto-Tuned Classical Model

Prophet takes a different approach from ARIMA. Instead of picking autoregressive and moving-average terms by hand, we supply the data and Prophet decomposes the forecast into trend, seasonality, and regressors automatically. This gives less manual control but provides sensible defaults for most business problems.

We load the retail sales data and format it for Prophet, which needs columns named ds and y instead of a DatetimeIndex. We keep temperature as a separate column because it drives some of the summer and winter spikes independently of the seasonal cycle.

We enable yearly seasonality and disable weekly and daily because the data are monthly. Then we call fit() and Prophet handles the rest.

The component plot breaks the forecast into three pieces. The trend shows the long-run direction. The yearly seasonality shows the annual cycle. The temperature effect shows how sales respond to temperature after seasonality is already accounted for.

When we compare Prophet to the non-seasonal ARIMA fit, Prophet captures the seasonal shape that ARIMA misses. ARIMA projects an approximately flat line because it lacks a seasonal component, while Prophet reproduces the summer and winter peaks.

ARIMA offers full control over parameters. We can run Ljung-Box tests, check normality, and compare AIC. Prophet provides sensible defaults and component plots with less transparency into the underlying mathematics. For a rapid business forecast Prophet is often appropriate. For situations where every modeling decision must be defensible, ARIMA provides more diagnostic material.
