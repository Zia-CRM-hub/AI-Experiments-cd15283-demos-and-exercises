# Exercise 1.4: Forecasting with BI Tools

The demo showed Tableau detecting weekly seasonality automatically at the daily level. Now you test what happens when you aggregate the same data to weekly level before forecasting.

Use `data/coffee_orders.csv` in Tableau.

## Tasks

1. **Daily forecast.** Create a line chart at daily granularity, add the forecast, and note whether the projected line has visible weekly bumps.

2. **Weekly aggregation.** Change the date pill from day to week. The chart now shows roughly 105 weekly points instead of 731 daily points. Add the forecast again and look at the projected line.

3. **Compare.** Does the weekly-level forecast still show weekly seasonality? Why or why not?

4. **Explain the difference.** The daily forecast captures the weekday pattern because each day is a separate point. The weekly forecast averages each seven-day block into one point. Which forecast is more useful for a shift manager who needs to schedule baristas by day, and which is more useful for a supplier who only delivers beans once a week?
