Demo: Training a Neural Forecasting Model

Monthly subscriber data for a streaming service follows an S-curve: rapid early growth that is now decelerating. The series also contains a COVID-driven increase and a subsequent dip from a price increase. ARIMA assumes linear dynamics, so it cannot represent these nonlinear features. N-BEATS can.

We load the subscriber data, plot it, and split at the end of 2023. We train N-BEATS with a two-year input history and a twelve-month forecast horizon. Quantile regression produces uncertainty bands, giving a range of plausible outcomes rather than a single point estimate.

We fit an ARIMA baseline on the same data for comparison.

When we plot both forecasts against actual subscriber counts, ARIMA projects a straight line that cannot follow the curvature. N-BEATS reproduces the nonlinear growth pattern because it learned the shape from the data. The uncertainty bands quantify the range of possible outcomes, which supports capacity planning and budgeting.

N-BEATS does not provide coefficients, Ljung-Box statistics, or AIC values. If a stakeholder asks why the curve bends at a particular point, the only answer is that the network learned the pattern from the data. For subscriber forecasting the shape itself is the primary requirement, and interpretability is secondary. For regulated industries where every modeling decision must be defensible, the lack of interpretability may be a limitation.
