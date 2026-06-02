Solution: Forecasting in Spreadsheets

A bakery owner needs a production plan for next week, and the only tool available is a spreadsheet. We start with 731 days of daily sales, ending on the last day of December 2024, and we need to project fourteen days forward.

The naive forecast is the simplest possible baseline. It copies the last observed value — whatever the bakery sold on the final day in the dataset — and repeats it for every day of the next two weeks. The formula is a single cell reference. This produces a completely flat projection. It ignores trend, seasonality, and even the fact that some days of the week are busier than others. But it is useful as a benchmark: any more sophisticated method must beat this number to justify its complexity.

The seven-day moving average smooths day-to-day noise by averaging the last week of actual sales. Because the window covers one full Saturday-to-Friday cycle, the day-of-week effects inside that window cancel each other out. The result is a single, more stable number than the naive forecast. It still projects as a flat line, but it is less likely to be thrown off by one unusually slow or fast final day.

The thirty-day moving average is smoother still, but that smoothness comes at the cost of responsiveness. Averaging over a full month dilutes recent changes. If sales rose in the last week, the thirty-day average barely notices because twenty-three older days pull the mean back down. The seven-day window is more useful when recent dynamics matter; the thirty-day window is more useful when the series is noisy and the priority is stability.

The TREND function fits a straight line through all 731 observations and extends it forward. The slope is positive: the bakery is growing by roughly one additional loaf every three days. That is actionable business intelligence — the owner can plan capacity expansion. But a straight line cannot bend. It cannot capture the Saturday bump, holiday spikes, or any curvature in the growth trajectory.

When we chart the last ninety days of actuals alongside all three forecasts, the visual tells the whole story. The actual sales trace a jagged weekly rhythm — higher on weekends, lower mid-week. Every forecast, however, is either a flat line or a straight line. None of them wiggle on Saturdays.

The key question at the end of the exercise is whether any of these methods can tell the owner to bake more on Saturdays. The answer is no. Naive, moving average, and trend all treat every day identically. Capturing day-of-week seasonality requires a model that explicitly decomposes the series into trend, seasonal, and residual components. That is where we turn next.
