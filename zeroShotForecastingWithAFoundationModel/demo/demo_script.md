Demo: Zero-Shot Forecasting with a Foundation Model

Chronos-2 was pretrained on millions of time series. It has not seen the subscriber data in this demo, but it recognizes general patterns such as S-curve growth from its training corpus. No fit() call is required.

The subscriber data are loaded with the same train-test split used in previous demos. Chronos-2 small is loaded and predict is called with one hundred samples for uncertainty estimation. No parameter selection, training, or waiting is involved. If Chronos-2 is not installed, the demo falls back to ARIMA.

ARIMA is fit as a baseline and both forecasts are plotted. Chronos-2 should reproduce the nonlinear growth shape while ARIMA projects a straight line.

A backtest is run on ARIMA using Darts' historical_forecasts, which advances the training window and generates forecasts at multiple historical points. This produces MAE, RMSE, and MAPE across many evaluation windows. A single forecast can be anomalous; backtesting averages across windows.

Foundation models shift the workflow from model selection and training to evaluation of general knowledge against specific data. For short series with limited training data, the foundation model often outperforms. For long, well-behaved series, a tuned ARIMA or N-BEATS may still be preferable.
