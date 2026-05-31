Demo: Zero-Shot Forecasting with a Foundation Model

Chronos-2 was pretrained on millions of time series. It has not seen the call volume data in this demo, but it recognizes general patterns such as seasonal cycles from its training corpus. No fit() call is required.

In this demo we use Chronos-2 to forecast monthly call volume without any training on the specific dataset.

We load the call volume data with the same train-test split used in previous demos. We load Chronos-2 small and call predict with one hundred samples for uncertainty estimation. No parameter selection, training, or waiting is involved. If Chronos-2 is not installed, we fall back to ARIMA.

We fit ARIMA as a baseline and plot both forecasts. On this data, the foundation model reproduces the seasonal pattern while ARIMA projects a straighter trend because it lacks the capacity to learn complex shapes without explicit seasonal terms.

We run backtests on both models using Darts' historical_forecasts, which advances the training window and generates forecasts at multiple historical points. This produces MAE, RMSE, and MAPE across many evaluation windows. A single forecast can be anomalous; backtesting averages across windows and gives a more reliable picture of model performance.

The error metrics table shows whether the foundation model's general knowledge is sufficient for this specific series. When the metrics favor Chronos-2, the pretraining has captured a pattern that applies here. When ARIMA wins, the specific dynamics of call volume differ from what the foundation model learned.

Foundation models shift the workflow from model selection and training to evaluation of general knowledge against specific data. For short series with limited training data, the foundation model often outperforms. For long, well-behaved series, a tuned classical model trained on the data directly may still be preferable.
