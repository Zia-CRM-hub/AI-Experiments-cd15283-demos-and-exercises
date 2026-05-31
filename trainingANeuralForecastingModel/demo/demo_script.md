Demo: Training a Neural Forecasting Model

Monthly subscriber data for a streaming service typically follows an S-curve. Initially there is rapid growth which eventually decelerates as the market saturates.
In this demonstration we investigate such subscriber curves using neural forecasting models. In particular, we use N-BEATS, a neural architecture that learns the shape of the series directly from the data rather than assuming a specific functional form.

The time series we are investigating today contains some features from real-world events like the onset of the COVID-19 pandemic that introduce non-linearities that are difficult for classical models to handle.
We load the subscriber data, plot it, and split at the end of 2023. The plot shows the S-curve shape and the train-test boundary.

Because neural networks are sensitive to scale, we normalize the training data before fitting N-BEATS. The model sees standardized values, which makes gradient descent more stable. After generating the forecast, we transform the predictions back to the original subscriber scale.

We train N-BEATS with a two-year input history and a twelve-month forecast horizon. Quantile regression produces uncertainty bands, giving a range of plausible outcomes rather than a single point estimate.

We fit an ARIMA baseline on the same data for comparison. When we plot both forecasts against actual subscriber counts, ARIMA projects a straight line that cannot follow the curvature. N-BEATS reproduces the nonlinear growth pattern because it learned the shape from the data. The uncertainty bands quantify the range of possible outcomes, which supports capacity planning and budgeting.

N-BEATS does not provide coefficients, Ljung-Box statistics, or AIC values. If a stakeholder asks why the curve bends at a particular point, the only answer is that the network learned the pattern from the data. For subscriber forecasting the shape itself is the primary requirement, and interpretability is secondary. For regulated industries where every modeling decision must be defensible, the lack of interpretability may be a limitation.
