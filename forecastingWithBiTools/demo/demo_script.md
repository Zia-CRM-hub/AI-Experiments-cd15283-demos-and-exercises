Demo: Forecasting with BI Tools

Spreadsheet forecasts built by hand produce flat projections. They do not capture the Saturday bump in bakery sales. Feeding the same 731-day dataset into Tableau yields different results.

In Tableau, placing Date on columns and Loaves Sold on rows produces the line chart. Activating Show Forecast generates a forward projection with visible weekly bumps instead of a flat line. Tableau detected the 7-day cycle automatically.

The Describe Forecast dialog shows that Tableau used an ETS (Error, Trend, Seasonal) model. It identified a slight upward trend, consistent with the TREND() result, and a seasonal period of 7 days. The spreadsheet methods could not detect this weekly pattern.

Tableau selected the ETS model automatically. The smoothing parameters are hidden, and the seasonality type (additive or multiplicative) is not user-configurable through this interface. This automation is sufficient when the only requirement is a forecasted number. It becomes a limitation when the forecast logic must be explainable or when the automatic detection is incorrect.

For full control over model selection, parameters, and seasonality assumptions, build the model in Python.
