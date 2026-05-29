Solution: Time-Series Modeling with statsmodels

Monthly airline passenger counts display a clear annual cycle. The relevant question is whether adding a seasonal component to the model is justified by the improvement in fit, given the extra complexity.

The data are split chronologically, holding out the last twelve months as the test set. Everything before is used for training. ARIMA(2,1,1) is fit with no seasonal terms and no exogenous variables. This model has no mechanism to distinguish summer from winter, so it treats the seasonal oscillation as noise. The prediction intervals are wide because the cycle is absorbed into the uncertainty term.

SARIMAX(1,1,1)(1,1,1,12) is then fit. The seasonal order directs the model to use patterns twelve months back. The resulting twelve-month forecast has tighter prediction intervals because the seasonal terms explain variation that ARIMA was forced to treat as random. Narrower intervals provide a smaller range of outcomes for planning.

AIC, BIC, and average interval width are compared. SARIMAX is lower on all three. AIC and BIC reward better fit while penalizing extra parameters; lower values indicate the additional complexity was justified. The plot shows both forecasts against train and test. ARIMA projects a flat line with wide bands. SARIMAX follows the seasonal peaks and troughs.
