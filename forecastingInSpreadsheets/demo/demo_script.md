Demo: Forecasting in Spreadsheets

A bakery has 731 days of sales data and needs a forecast for next week's production. This demo shows what spreadsheet functions alone can accomplish.

The naive forecast repeats the last observed value. Take the final day's sales and copy it forward for two weeks. This produces a flat baseline.

The moving average smooths random variation by averaging over a window. A 7-day window covers one full week, so day-of-week effects within that window cancel each other. A 30-day window is smoother but reacts more slowly to recent changes because it averages over a longer period.

TREND fits a straight line through all 731 days. In this case the slope is positive: the bakery is growing by roughly one additional loaf every three days. That reveals long-term growth, but a straight line cannot capture curvature or day-of-week effects such as Saturdays being fifteen percent busier than Mondays.

All three methods return a single point estimate. None of them distinguish Saturday from Wednesday. Capturing weekly seasonality requires decomposition or a seasonal model.
