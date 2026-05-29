Solution: Training a Neural Forecasting Model

Subscriber growth for a streaming service follows an S-curve: rapid early growth that decelerates as the market saturates. ARIMA assumes linear dynamics and therefore projects a straight line. N-BEATS can learn nonlinear shapes. The relevant question is how much history the model needs to learn the shape correctly.

The subscriber data are loaded and split at the end of 2023. Two N-BEATS configurations are trained. The short window uses twelve months of history and predicts six months ahead. The long window uses thirty-six months and predicts twelve months ahead. Both use quantile regression, so they output a distribution at each step rather than a single number. The 0.5 quantile is the median forecast. The 0.05 and 0.95 quantiles form a 90 percent prediction interval.

The short window has seen only the most recent year of the curve. It may overshoot or undershoot the inflection because it has not seen the full S-shape. The long window has seen three years, including the early explosive phase and the current deceleration. It learns the inflection point from the data.

RMSE on the test set is compared. For S-curve data, the long window usually wins because the model needs to see the entire arc to predict the trajectory. More history is not always better, however. For noisy series, a shorter window can avoid overfitting to old patterns that no longer apply.

The plot shows train, test, and both forecasts with their quantile bands. The short-window forecast may flatten or spike where the long window follows the curve smoothly. The shape difference shows the impact of choosing the right window length.
