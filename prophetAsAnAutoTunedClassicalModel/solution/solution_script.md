Solution: Prophet as an Auto-Tuned Classical Model

We use Prophet to forecast retail sales for the holiday season. The question is whether an auto-tuned model can match the accuracy of the manual specification we built earlier.

The retail sales data shows a clear annual cycle with summer and winter peaks. Temperature helps explain some of the variation because warmer months drive outdoor purchases and colder months drive holiday shopping.

We format the data for Prophet by renaming the date column to ds and the sales column to y. We add temperature as a regressor. Prophet discovers the trend and seasonality automatically. The component plot shows the long-run growth trend, the twelve-month seasonal wave, and the temperature effect.

On the test set, Prophet captures the seasonal peaks without us having to specify any seasonal orders manually. The MAPE is low enough for operational planning. The trade-off is transparency. Prophet tells us what it found but not why it found it. ARIMA gives us coefficients, p-values, and diagnostic tests we can show to a regulator.

For a business forecast where speed matters more than auditability, Prophet is the right choice. For a regulated environment where every assumption must be documented, ARIMA or SARIMAX still wins.
