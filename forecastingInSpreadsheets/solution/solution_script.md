Solution: Forecasting in Spreadsheets

The goal of this exercise is to determine which simple forecast is most accurate when the future is not known in advance. We hold out the last fourteen days of bakery sales and build four forecasts from the first 717 days only.

The naive forecast repeats the last training value across the holdout. It accumulates roughly thirteen hundred loaves of total error because sales kept climbing while the projection stayed flat.

The seven-day moving average stays within about eight hundred loaves. It carries recent levels forward without drifting too far. The thirty-day moving average is slightly worse at eight forty because averaging a full month pulls the mean away from the most recent week when the series is trending upward.

The trend line overshoots at nine sixty. The straight line that fits two years of data projects further than the actual growth over a two-week window. The slope is correct for the long run but not for a short holdout.

The absolute errors are summed for each method. The seven-day moving average is the most accurate of the four baselines on this holdout. The last two weeks of actuals stayed near the week before it, so a forecast that carries recent levels forward beats one that extrapolates a long-term slope.
