Demo: Fitting ARIMA and SARIMAX with statsmodels

Monthly airline passenger counts display a clear annual cycle. The relevant question is whether adding a seasonal component to the model is justified by the improvement in fit, given the extra complexity.

We load the data and split chronologically, holding out the last twelve months as the test set. Everything before becomes the training set.

We fit an ARIMA model with two autoregressive terms, one difference, and one moving-average term, and no seasonal component. Because this model cannot distinguish July from January, it treats the seasonal oscillation as noise.

We fit a SARIMAX model with the same non-seasonal terms plus a seasonal component at lag twelve. The model now recognizes the annual pattern.

We compare AIC, BIC, and average interval width. SARIMAX wins on all three. AIC and BIC reward better fit while penalizing extra parameters. The prediction intervals are wider for ARIMA and tighter for SARIMAX because the seasonal terms explain variation that ARIMA was forced to treat as random.

The plot shows both forecasts against train and test. ARIMA projects a flat line with wide bands. SARIMAX follows the seasonal peaks and troughs.
