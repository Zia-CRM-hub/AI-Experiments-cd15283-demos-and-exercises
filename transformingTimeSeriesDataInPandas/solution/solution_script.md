Solution: Transforming Time-Series Data in pandas

The exercise uses the same solar farm data as the demo but approaches it from a completely different angle. Instead of inspecting rolling statistics and applying a raw first difference, we remove the seasonal pattern first and see what is left.

We load three years of daily energy production and compute the average output for each calendar month across all years. January averages around forty kilowatt-hours while July averages around one hundred twenty. We map every day to its monthly average and subtract it from the raw observation.

The original series shows the familiar seasonal arc climbing toward summer and dropping in winter. After subtracting the monthly averages, the deseasonalized series hovers around zero with the seasonal arc flattened out. The scale changes from roughly twenty to one hundred forty kilowatt-hours down to roughly plus or minus twenty kilowatt-hours.

We run the Augmented Dickey-Fuller test on the deseasonalized series. The p-value is near zero, well below zero point zero five. Removing the seasonal mean is enough because the non-stationarity in this data was purely seasonal. There is no remaining trend after the monthly pattern is removed.

We also apply first differencing to the deseasonalized series to show that it still works, but it is unnecessary here because seasonal adjustment alone already achieved stationarity. The differenced values center tightly around zero and the ADF p-value is also well below zero point zero five.
