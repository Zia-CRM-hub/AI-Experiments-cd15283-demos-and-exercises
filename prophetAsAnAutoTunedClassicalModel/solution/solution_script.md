Solution: Prophet as an Auto-Tuned Classical Model

Prophet uses a different approach from ARIMA. Instead of specifying orders manually, you supply the data and Prophet decomposes the forecast into trend, seasonality, and regressors automatically. The relevant question is whether that convenience comes at a cost in accuracy.

The electricity demand data are loaded and split at the end of 2023. Prophet requires a DataFrame with columns ds and y, not a DatetimeIndex, so the index is reset and renamed. avg_temp_f is kept as a separate column because temperature drives some of the summer and winter spikes independently of the seasonal cycle.

Prophet is instantiated with yearly seasonality enabled and weekly and daily seasonality disabled because the data are monthly. Temperature is added as a regressor. Calling fit() trains the model. The component plot decomposes the forecast into three pieces: trend shows the long-run direction, yearly seasonality shows the annual cycle, and the temperature effect shows how demand responds to temperature after seasonality is already accounted for.

A future DataFrame covering the test period is constructed and merged with the actual temperatures. In production, weather forecasts would be used; actuals are used here for a fair comparison. Prediction produces the last twelve rows. MAE and MAPE against actual test demand measure the auto-tuned model's performance.

The forecast plot overlays Prophet against actuals. Prophet captures the seasonal peaks automatically because it decomposes the series rather than requiring you to specify seasonal orders. The comparison with the manual SARIMAX specification from the previous exercise shows whether the auto-tuned approach achieves comparable accuracy.
