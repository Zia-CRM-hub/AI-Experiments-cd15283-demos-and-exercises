Demo: Forecasting with BI Tools

We load three years of daily coffee order data into Tableau and drag Date onto the columns shelf and Orders onto rows. The line chart shows the daily history.

We right-click the chart and choose Show Forecast. Tableau extends the line past the last data point. The projection is not flat; it has a repeating weekly shape. The Saturday peaks and Monday dips from the historical line continue into the future.

We open Describe Forecast to see what Tableau chose. It used an ETS model with a seven-day seasonal period. The tool found the weekly cycle on its own.

The forecast is useful when we need a projected number quickly and do not want to configure a model by hand. The limitation is that we cannot see the smoothing parameters or change the seasonality type. The model is a black box.

When the forecast logic must be explainable or when we need to override the automatic choice, we build the model ourselves.
