Demo: Prophet as an Auto-Tuned Classical Model

When a retail chain needs a sales forecast, the analyst faces a choice. They can build a model manually by selecting autoregressive and moving-average terms, running diagnostic tests, and iterating until the residuals look like white noise. Or they can use an auto-tuned approach that discovers the structure from the data with less manual intervention. Prophet is the auto-tuned option.

In this demo we use monthly retail sales data to see how Prophet handles a real business forecasting problem. The series has an annual cycle and a temperature regressor that drives some of the summer and winter spikes independently of the seasonal pattern.

We load the data and format it for Prophet, which needs columns named ds and y instead of a DatetimeIndex. We keep temperature as a separate column because it explains within-month variation that pure seasonality might miss.

We enable yearly seasonality and disable weekly and daily because the data are monthly. We add temperature as an extra regressor. Then we call fit() and Prophet handles the decomposition automatically. We then project forward the data in time with temperature so that we can predict using this future data.

The component plot breaks the forecast into three pieces. The trend shows the long-run direction. The yearly seasonality shows the annual cycle. The temperature effect shows how sales respond to temperature after seasonality is already accounted for.

When we compare Prophet to a baseline fit without a seasonal component, Prophet captures the seasonal shape that the baseline misses. The baseline projects an approximately flat line because it cannot see the annual cycle, while Prophet reproduces the summer and winter peaks.

ARIMA offers full control over parameters. We can run Ljung-Box tests, check normality, and compare AIC. Prophet provides sensible defaults and component plots with less transparency into the underlying mathematics. For a rapid business forecast Prophet is often appropriate. For situations where every modeling decision must be defensible, ARIMA provides more diagnostic material.
