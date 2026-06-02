Solution: Running Time-Series Diagnostics in Python


In this demo, we are investigating electricity demand and exploring diagnostics to supplement models in our analyses.

We load the electricity demand data and split it at the end of 2023. We start with a basic ARIMA model — two autoregressive terms, one difference, and one moving-average term. It runs and converges, but the diagnostics immediately flag problems. The residual ACF shows a massive spike at lag twelve sitting well above the confidence band, and Ljung-Box returns a p-value of essentially zero. That spike is the annual seasonality — summer peaks and winter troughs — that this ARIMA has no mechanism to capture. It is just sitting there in the residuals, fully predictable, which means the model is throwing away information.

We fix that by adding seasonal terms. We fit a SARIMAX with the same non-seasonal structure plus a seasonal component at lag twelve, and we include average temperature as an exogenous regressor. Temperature explains some within-month variation, and the seasonal terms absorb the annual cycle. The residual ACF now shows no significant spike at lag twelve. Ljung-Box shifts to zero point zero five zero seven — right on the edge of passing — while AIC and BIC both drop by roughly four hundred points from the ARIMA values.

The ARIMA never captured the annual cycle, so it shows up as a lag-twelve spike in the residuals with Ljung-Box p near zero point zero zero zero one. The SARIMAX absorbed that cycle with seasonal terms and temperature, passes Ljung-Box at p near zero point zero five, and wins on AIC and BIC by roughly four hundred points each. SARIMAX is the model that goes to production.
