Demo: Fitting ARIMA and SARIMAX with statsmodels

Seasonal patterns show up in all kinds of real world time series, from the number of customers you might expect at your restaurant to the number of users trying to connect to your website. 
 To properly account for htese seasonal variations, models must be configured with seasonal terms, otherwise those peaks get absorbed into the noise and the forecast flattens out. 
 
In this demo, we use monthly airline passengers to see how this works in practice.

We load the data and split chronologically, holding out the last twelve months.

We fit a plain ARIMA model with two autoregressive terms, one difference, and one moving-average term, but no seasonal c
omponent. Because this model cannot see the annual cycle, it treats the seasonal oscillation as noise. 

Next we add a seasonal component at lag twelve and refit. Now the model can appropriately capture the annual pattern.

We compare AIC, BIC, and average interval width. The seasonal model wins on all three. Lower AIC and BIC mean the extra parameters were worth the improvement in fit. Tighter intervals mean a more reliable forecast.


The forecast follows the seasonal peaks and the prediction intervals tighten because the model no longer has to absorb that variation into the noise term.


The plot overlays both forecasts against the actuals. The plain model misses every seasonal peak. The seasonal model tracks the actuals through the test year.
