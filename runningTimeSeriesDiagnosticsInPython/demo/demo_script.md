Demo: Running Time-Series Diagnostics in Python

Diagnosing whether a model captures the structure in the data is a critical step in time-series forecasting. Aggregate statistics can make a model appear adequate while residuals still contain unmodeled structure. Visual inspection of residuals and formal tests are both necessary whether your data contain hidden trends.

In this example, we fit both ARIMA and SARIMAX models and then examine the residuals. Good residuals resemble random noise scattered around zero. Bad residuals show visible trends or repeating patterns.

One tool for analyzing residuals is the autocorrelation function. When we examine the ACF of the residuals we can find remaining patterns by looking for spikes above the confidence band that indicate structure the model failed to capture.

Another tool is the Ljung-Box test which complements the ACF assessment. A p-value above 0.05 means the residuals are consistent with white noise. A p-value below 0.05 means structure remains. We also check normality because prediction intervals assume normality. If residuals are non-normal, the stated confidence level is approximate.

We compare AIC and BIC, with lower values indicating better fit. On this dataset SARIMAX has lower information criteria, which aligns with the diagnostic results. The model with seasonal terms and temperature leaves less structure in the residuals and is therefore the more reliable choice.
