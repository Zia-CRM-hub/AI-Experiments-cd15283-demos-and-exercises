Solution: Transforming Time-Series Data in pandas

Before fitting ARIMA on a time series, we need to know whether the data is already stationary or if it needs to be transformed. In this exercise, we look at two examples: daily bike-share rides and Melbourne temperatures.

We start by computing 30-day rolling means and standard deviations for each series, then run the Augmented Dickey-Fuller test on both raw series. 

We apply differencing to the rides, replacing each value with the day-over-day change. When we re-run the ADF test on the differenced series, we confirm it is now stationary.


this set of plots shows side-by side how the patterns of the data look in the regular and differenced data. 

 The rolling mean traces a clear seasonal wave, high in summer and low in winter, bounded by a one-standard-deviation band. The bottom-left panel shows the differenced rides oscillating around zero. The top-right panel shows the Melbourne temperatures with a flat rolling mean and no visible trend. The bottom-right panel shows the differenced temperatures also centered on zero.
