Solution: Zero-Shot Forecasting with a Foundation Model

The demo compared Chronos-2 against ARIMA on monthly call volume. This solution uses subscriber data for a streaming service: an S-curve from 2020 to 2024 with COVID-driven acceleration and subsequent deceleration. The question is not just whether zero-shot forecasting works, but how much context it needs and whether a naive baseline can outperform it.

We load the subscriber data and split at the end of 2023, leaving 2024 as the test period. The plot shows the full S-curve: flat pre-launch, explosive growth during lockdowns, and gradual flattening as the market saturates.

We fit two baselines. ARIMA(2,1,2) is trained directly on the series. The seasonal naive forecast repeats the last twelve months of training data for each month in the test period. This naive benchmark costs nothing and requires no library installation, but it cannot capture trend changes.

We initialize Chronos-2 small. If it is not installed we fall back to ARIMA, which lets the notebook run anywhere but would not be acceptable in production.

We evaluate all three models at three horizons: six, twelve, and eighteen months. For each horizon we compute MAE, RMSE, and MAPE. The seasonal naive forecast is often competitive at short horizons because subscriber counts are stable year over year, but it degrades as the S-curve flattens because it repeats last year's growth rate regardless of deceleration.

Chronos-2 takes historical context as input. We test whether the amount of context matters by comparing forecasts generated from the last twelve months versus the full training set. The full set usually wins because the foundation model benefits from seeing the entire arc, but the improvement is modest. Foundation models compress training data into weights; the context window is a prompt, and once the model recognizes the general shape, additional history yields diminishing returns.

The twelve-month forecast comparison plot overlays training data in gray, actuals in black, ARIMA in blue dashed, seasonal naive in green dotted, and Chronos in orange dash-dot with uncertainty bands. The zoomed test-period plot removes the training data and focuses on 2024. The uncertainty bands narrow when the history is stable and widen around inflection points.

A single forecast can be lucky. We run backtests for ARIMA and Chronos with a three-month stride and a twelve-month horizon. The backtest shows where each model is consistently accurate and where it drifts. Chronos tracks the actuals closely through most of the evaluation period but diverges where the subscriber pattern differs from what the foundation model encountered during pretraining.

At six and twelve months, Chronos typically posts lower MAE and MAPE than both baselines. At eighteen months the gap narrows and ARIMA becomes competitive. The degradation is gradual rather than abrupt.

For operational planning, a twelve-month plan can be generated once per quarter. An eighteen-month plan should be refreshed every six months. The seasonal naive forecast is the pragmatic baseline for rough numbers. ARIMA with a seasonal term is cheaper than Chronos in compute and dependencies. Chronos is worth the overhead only when the team needs uncertainty quantification without building a custom probabilistic model, or when the series has complex features that classical models cannot capture. On this specific subscriber series, a tuned classical model is probably the right choice.
