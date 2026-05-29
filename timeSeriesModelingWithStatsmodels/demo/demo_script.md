Demo: Fitting ARIMA and SARIMAX with statsmodels

Eight years of monthly electricity demand from a regional utility, together with average temperatures, are used to forecast twelve months ahead for capacity planning. Two models are fit to the same dataset: an ARIMA model without seasonality or exogenous variables, and a SARIMAX model with seasonal terms and temperature.

The data are loaded and split into training (through 2023) and test (2024) sets. Before selecting model orders, the series is seasonally differenced at lag 12 to remove the annual cycle. ACF and PACF are computed on the differenced series. A spike at lag 1 in the ACF indicates an MA(1) component, and seasonal spikes at lag 12 indicate the need for seasonal terms.

First, ARIMA(2,1,1) is fit without seasonality and without temperature. The model converges and produces forecasts, but the prediction intervals are wide because the annual cycle is unmodeled. Without seasonal structure, the model cannot distinguish between July and January demand.

Next, SARIMAX(1,1,1)(1,1,1,12) is fit with temperature as an exogenous variable. The AIC is substantially lower than the ARIMA fit, indicating that temperature improves model fit. Forecasting with SARIMAX requires future temperature values. Seasonal averages from the training period are used as a proxy; a production system would use actual weather forecasts.

The SARIMAX prediction intervals are tighter than those from ARIMA. The seasonal component and the temperature variable explain variation that ARIMA absorbs into the noise term. Tighter intervals reduce the range of demand that grid operators must plan for, which directly improves capacity planning.
