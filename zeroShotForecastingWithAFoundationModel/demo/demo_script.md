Demo: Zero-Shot Forecasting with a Foundation Model

Foundation models like Chronos-2 have been pretrained on millions of time series. It has not seen the call volume data in this demo, but it recognizes general patterns such as seasonal cycles and trend from its training corpus.

In this demo we use Chronos-2 to forecast monthly call volume without any training on the specific dataset. The series spans six hundred months, with four hundred eighty months of training history and one hundred twenty months in the test period.

We load the call volume data and split after month four hundred eighty. The full series plot shows all six hundred months as a simple month index, with the train-test split marked at month four hundred eighty.

We load the pretrained Chronos-2 model from the HuggingFace hub, giving it an input chunk length of one hundred twenty months so it can see a full decade of history. We hand it the training data and it returns a point forecast for the full test period.

We fit a seasonal ARIMA baseline and plot both forecasts. The comparison plot shows the last three years of training data in gray for context, then the full one hundred twenty months of actuals and both forecasts overlaid. The forecasts track the seasonal peaks and the upward trend across the entire test period.

The error metrics table shows whether the foundation model's general knowledge is sufficient for this specific series. With one hundred twenty months of context, Chronos-2 matches the SARIMA baseline across the full test period.
