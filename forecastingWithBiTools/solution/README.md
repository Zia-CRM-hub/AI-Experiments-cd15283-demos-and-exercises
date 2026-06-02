# Solution 1.4: Forecasting with BI Tools

The daily forecast shows weekly bumps because Tableau detects the 7-day cycle from the daily data. At weekly aggregation, each point is already an average over seven days, so the weekly seasonality disappears. The projected line is smoother and the confidence bands are tighter because there is less noise at the weekly level.

The daily forecast is more useful for the shift manager who needs to know whether to schedule extra baristas on Saturdays. The weekly forecast is more useful for the supplier who only delivers beans once a week. The same tool gives different answers depending on how you group the data before asking it to forecast.
