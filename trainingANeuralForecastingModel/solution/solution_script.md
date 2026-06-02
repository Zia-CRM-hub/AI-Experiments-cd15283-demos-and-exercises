Solution: Comparing Forecasting Architectures on Volatility Data

The real test of a forecasting model is not how well it tracks a smooth growth curve or whether it can pick up on seasonal retail trends but whether it can trace a series that is highly volatile.

In this solution we use monthly measurements of the stock market volatility index, the VIX, from 1990 to 2026. We load the daily VIX data and resample to monthly means, giving us four hundred thirty-seven observations. The series oscillates around a long-term mean near twenty with no trend, no S-curve, no clear seasonality, and occasional violent spikes during market stress. We split at the end of 2023, leaving 2024 and 2025 for the test period. Most of 2024 is calm, ranging from twelve to twenty, then April 2025 jumps to nearly thirty-two — the largest single value in the test period by a wide margin.

The first is a SARIMAX model with one autoregressive term, one difference, one moving-average term, and a seasonal component at lag twelve.

The second is Prophet with yearly seasonality enabled and daily and weekly seasonality disabled.

The third is N-BEATS with a thirty-six-month input window and a twelve-month output window, run through a Scaler and inverse-transformed back to VIX scale.

The forecast comparison plot overlays all three models against actuals from 2024 onward. The zoomed test-period plot focuses on the April 2025 jump, which is the critical event. None of the models predicted it, which is exactly what you would expect from a rare exogenous shock. SARIMAX reverts fastest afterward. Prophet lags slightly because it treats the jump as a changepoint. N-BEATS widens its bands but does not capture the peak.

The error metrics table shows MAE, RMSE, and MAPE for all three models on the full test period. SARIMAX posts the lowest errors because mean reversion is the dominant signal in VIX.

Because a single forecast at one horizon can be lucky. We run a backtest for N-BEATS — twelve-month horizon, twelve-month stride, walking forward through history — and print MAE and RMSE across all the historical windows instead of just one.

The multi-horizon table slices the same predictions at six, twelve, eighteen, and twenty-four months. Prophet is the worst model at every horizon, with MAE between three point seven and four point eight regardless of where you cut the window. At six months, N-BEATS leads with an MAE under one, ahead of SARIMAX around one point seven. By twelve months, SARIMAX and N-BEATS are both under two. At eighteen and twenty-four months, SARIMAX holds near two point three to two point four while N-BEATS climbs past three point four.

The residual plots show whether each model systematically overshoots or undershoots. SARIMAX residuals cluster near zero in calm months but spike after volatility events. N-BEATS residuals are largest at inflections because the architecture projects the prior level forward and misses the reversal.

For deployment, we recommend SARIMAX for central tendency at short horizons and N-BEATS for uncertainty quantification. Never trust a single point forecast for volatility.
