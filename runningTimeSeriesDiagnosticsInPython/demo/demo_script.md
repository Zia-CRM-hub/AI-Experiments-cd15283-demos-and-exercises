Demo: Running Time-Series Diagnostics

Diagnosing whether a model captures the structure in the data is a critical step in time-series forecasting. Aggregate statistics can make a model appear adequate while residuals still contain unmodeled structure. Visual inspection of residuals and formal tests are both necessary.

This demo fits ARIMA(2,1,1) and SARIMAX(1,1,1)(1,1,1,12) with temperature, then examines the residuals. Good residuals resemble random noise scattered around zero. Bad residuals show visible trends or repeating patterns. The ACF of the residuals reveals remaining autocorrelation: spikes above the confidence band indicate structure the model failed to capture.

The Ljung-Box test formalizes the ACF assessment. A p-value above 0.05 means the residuals are consistent with white noise. A p-value below 0.05 means structure remains. Normality of residuals is also checked because prediction intervals assume normality. If residuals are non-normal, the stated confidence level is approximate.

AIC and BIC are compared, with lower values indicating better fit. On this dataset SARIMAX has lower information criteria, which aligns with the diagnostic results. The model with seasonal terms and temperature leaves less structure in the residuals and is therefore the more reliable choice.
