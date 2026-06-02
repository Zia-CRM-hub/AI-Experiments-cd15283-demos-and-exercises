# Exercise 1.2: Forecasting in Spreadsheets

The demo showed four methods projecting forward from day 731. Now you test whether any of them would have been accurate on data you already have.

Use the same `bakery_sales.csv` in Google Sheets. Hide the last 14 days — days 718 through 731 — and pretend you do not know them. Build your forecasts using only days 1 through 717, then compare your predictions to the actuals for days 718 through 731.

## Tasks

1. **Naive holdout forecast.** Reference the last cell of the training period (B717) and copy it forward for all 14 hidden days. Compute the absolute error for each day: `=ABS(forecast - actual)`.

2. **Moving-average holdout forecasts.** Build 7-day and 30-day moving averages from the training period only, then project them forward for the 14 hidden days. Compute absolute errors for both.

3. **TREND holdout forecast.** Fit `TREND()` through days 1-717 only, then extend it to days 718-731. Compute absolute errors.

4. **Total error.** Sum the 14 absolute errors for each method. Which method was most accurate on this holdout period?

5. **Does the winner matter?** The best method on this historical test is not necessarily the best method for next week. Explain why or why not.
