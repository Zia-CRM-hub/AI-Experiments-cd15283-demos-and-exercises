Solution: Comparing Forecasting Architectures on Volatility Data

The demo showed N-BEATS outperforming ARIMA on a smooth subscriber S-curve. This solution tests what happens when the same models face noisy financial data: monthly mean VIX from 1990 to 2026.

The plot shows no smooth trend. The series oscillates around a long-term mean near twenty, with large spikes during market stress. This is the opposite of the subscriber data. The question is not whether neural models can learn a curve, but which architecture survives volatility.

We resample daily VIX closes to monthly means. This gives us four hundred thirty-seven observations, which is enough history for all three models to find patterns but short enough that overfitting is a real risk.

We split at the end of 2023. The test period covers 2024 and 2025, including the post-election volatility spike of late 2024.

We fit SARIMAX(1,1,1)(1,0,1,12) on the training data. The seasonal component captures annual effects in volatility, and the moving-average term provides mean reversion. This is the classical benchmark.

We fit Prophet with yearly seasonality enabled and daily and weekly seasonality disabled. Prophet detects changepoints automatically, which may help with regime shifts. We convert the Darts TimeSeries to Prophet's ds-y format, fit, and generate a future dataframe spanning the test period.

We fit N-BEATS with a thirty-six-month input window and a twelve-month output window. Because neural models are sensitive to scale, we initialize a Scaler, fit it on the training data, transform, fit the model, predict, and inverse-transform back to VIX scale. Quantile regression produces uncertainty bands.

The forecast comparison plot overlays all three models against actuals. SARIMAX projects a mean-reverting path. Prophet follows the trend it detects. N-BEATS projects forward from recent levels with wide uncertainty bands.

The zoomed test-period plot focuses on 2024 and 2025. The late-2024 spike is the critical event. None of the models predicted it. SARIMAX reverts fastest. Prophet lags slightly because it treats the spike as a changepoint rather than a reversion target. N-BEATS widens its bands but does not capture the peak.

The error metrics table tells the story. SARIMAX typically posts the lowest MAE and RMSE because mean reversion is the dominant signal in VIX. Prophet is competitive but can overfit to local trends. N-BEATS trails because it has no explicit mean-reversion mechanism and the training data contains few examples of extreme volatility for it to learn from.

A single forecast can be lucky. We run backtests for SARIMAX and N-BEATS with a twelve-month forecast horizon and a three-month stride, starting at eighty percent of the series. Prophet does not support Darts backtests directly, so we exclude it. SARIMAX wins in calm decades because mean reversion is stable. N-BEATS can outperform during transitional regimes, but on this noisy series the simpler model is more robust.

For deployment, we recommend SARIMAX for the central tendency and N-BEATS for the uncertainty bands. The combination gives you a well-understood baseline plus a risk envelope from the neural model. Never trust a single point forecast for volatility. The widening bands are the most useful output: they tell you exactly when the model is uncertain, which is when you need larger hedges.
