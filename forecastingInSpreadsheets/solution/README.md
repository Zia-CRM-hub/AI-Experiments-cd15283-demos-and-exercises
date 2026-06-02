# Solution 1.2: Forecasting in Spreadsheets

Open `bakery_sales_solution.xlsx` to see the completed holdout validation workbook.

The 7-day moving average is most accurate on the holdout period. Its total absolute error over 14 days is roughly 810 loaves, compared to roughly 840 for MA30, 960 for TREND, and 1310 for naive. The flat forecasts drift further from actuals each day because the bakery is growing, but the 7-day window stays close enough to recent levels to beat the trend line on this short horizon.
