Demo: Transforming Time-Series Data in pandas

Most forecasting models assume stationarity: the statistical properties that generate the series do not change over time. Real data rarely satisfies this assumption, so checks and transformations are necessary.

This demo uses cleaned daily ride counts from a bike-sharing service. The first check is a 30-day rolling mean and rolling standard deviation. The rolling mean traces a seasonal wave, high in summer and low in winter. A changing mean violates stationarity. The rolling standard deviation stays approximately constant, so the variance is stable.

Rolling statistics provide a visual check. A formal test is the Augmented Dickey-Fuller test, which returns a test statistic and a p-value. A p-value below 0.05 indicates stationarity; above 0.05 indicates non-stationarity. The ADF test on the raw series rejects stationarity, confirming the visual evidence.

Differencing removes the level and usually the long-term trend. In pandas, .diff() replaces each observation with the change from the previous day. The raw value of 4,200 rides becomes +150 rides relative to the day before. ADF is rerun on the differenced series and now indicates stationarity.

The original series shows the seasonal wave. The differenced series oscillates around zero with no visible trend. ARIMA-style models use the differenced series internally.

Train-test splits for time series must preserve chronological order. Unlike many machine learning workflows, random shuffling is invalid. The last contiguous block is held out as the test set because forecasting predicts future values from past values.
