Demo: Zero-Shot Forecasting with a Foundation Model

Chronos-2 was pretrained on millions of time series. It has not seen the call volume data in this demo, but it recognizes general patterns such as seasonal patterns from its training corpus. No fit() call is required.

We load the call volume data with the same train-test split used in previous demos. We load Chronos-2 small and call predict with one hundred samples for uncertainty estimation. No parameter selection, training, or waiting is involved. If Chronos-2 is not installed, we fall back to ARIMA.

We fit ARIMA as a baseline and plot both forecasts. Chronos-2 should reproduce the seasonal pattern while ARIMA projects a straight line.

We run a backtest on ARIMA using Darts' historical_forecasts, which advances the training window and generates forecasts at multiple historical points. This produces MAE, RMSE, and MAPE across many evaluation windows. A single forecast can be anomalous; backtesting averages across windows.

Foundation models shift the workflow from model selection and training to evaluation of general knowledge against specific data. For short series with limited training data, the foundation model often outperforms. For long, well-behaved series, a tuned ARIMA or N-BEATS may still be preferable.
