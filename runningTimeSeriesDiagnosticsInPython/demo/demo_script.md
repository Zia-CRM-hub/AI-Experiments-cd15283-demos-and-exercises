Demo: Running Time-Series Diagnostics

Diagnosing whether a model captures the structure in the data is a critical step in time-series forecasting. Aggregate statistics can make a model appear adequate while residuals still contain unmodeled structure. Visual inspection of residuals and formal tests are both necessary whether your data contain some hidden trends.

In this example, we fit both arima and sarimax models then examines the residuals. Good residuals resemble random noise scattered around zero. Bad residuals show visible trends or repeating patterns. 

One tool in our toolkit for analyzing residuals is the auto-correlation function. By examining the auto correlation function of the residuals we can find any remaining patterns by looking for spikes above the confidence band that indicate structure the model failed to capture.

Another tool in our tool kit is the Ljung-Box test which compliments the ACF assessment. A p-value above 0.05 means the residuals are consistent with white noise. A p-value below 0.05 means structure remains. Normality of residuals is also checked because prediction intervals assume normality. If residuals are non-normal, the stated confidence level is approximate.

AIC and BIC are compared, with lower values indicating better fit. On this dataset SARIMAX has lower information criteria, which aligns with the diagnostic results. The model with seasonal terms and temperature leaves less structure in the residuals and is therefore the more reliable choice.
