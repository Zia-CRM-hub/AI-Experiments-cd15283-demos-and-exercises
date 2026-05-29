Solution: Transforming Time-Series Data in pandas

Two series with different properties must be evaluated for stationarity before fitting ARIMA. The bike-share rides exhibit a clear seasonal wave, with high counts in summer and low counts in winter. The mean drifts over time, which is the signature of a non-stationary series. The temperature series oscillates around a fixed level with no long-term drift. Only the rides require differencing.

Rolling statistics are computed for both series. A 30-day rolling mean on the rides traces the seasonal wave. The rolling standard deviation remains approximately constant, indicating stable variance. A drifting mean with stable variance points to differencing rather than a log transform. The temperature rolling mean is flat from the outset.

The Augmented Dickey-Fuller test confirms the visual assessment. The rides return a p-value above 0.05, indicating non-stationarity. First differencing with diff().dropna() replaces each value with the day-over-day change. The original value of 4,200 rides becomes +150 rides relative to the prior day. This removes the level and the seasonal trend. ADF on the differenced series returns a p-value below 0.05, confirming stationarity. The temperatures pass ADF on the raw series and are left unchanged.

The plot overlays the original rides with the rolling mean and a one-standard-deviation band. Below it, the differenced series is shown with a zero line. The original displays the seasonal wave; the differenced version oscillates around zero.
