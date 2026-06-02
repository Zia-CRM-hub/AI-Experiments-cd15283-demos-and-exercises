Solution: Forecasting with BI Tools

After building forecasts by hand in a spreadsheet, we feed the same 731 days of bakery sales into a BI tool and watch what happens when the software builds the model for us.

Tableau connects to the CSV as a text file, recognizes the date column, and produces a line chart of daily loaves sold. With one right-click, Show Forecast projects the series forward. The projected line is no longer flat. It rises and falls in a weekly rhythm, mirroring the Saturday bump that our spreadsheet methods completely missed.

The Describe Forecast panel reveals why. Tableau selected an ETS model — Error, Trend, Seasonal — and determined that an additive formulation fits best. It detected a slight upward trend, consistent with the positive slope we saw in the TREND function, and it identified a seasonal period of exactly seven days. The weekly cycle is now part of the forecast rather than noise to be averaged away.

Compared to Exercise 1.2, the improvement is stark. The naive forecast was a single number. The moving averages were single numbers. The trend was a straight line. None of them could answer the question of whether Saturday needs more dough. Tableau’s automatic ETS does, because it models the seasonal component explicitly.

But automation comes with a cost. The smoothing parameters are hidden inside the black box. We cannot see the alpha, beta, or gamma values. We cannot choose additive versus multiplicative seasonality — Tableau made that decision for us. If the automatic detection misidentified the seasonal period, or if the bakery’s weekly pattern changed during the dataset, there is no lever to pull.

For a small business owner who simply needs a number for next week’s order, that tradeoff is acceptable. For an analyst who must explain why the forecast says what it says, or who needs to intervene when the model drifts, the lack of transparency is a liability. The next section of the course shows how to build the same family of models in Python, preserving the convenience of automatic detection while restoring full control over every parameter.
