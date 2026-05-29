Solution: Zero-Shot Forecasting with a Foundation Model

Chronos-2 was pretrained on millions of time series. It has not seen the call volume data in this exercise, but it recognizes general patterns from its training corpus. No parameter selection or training loop is required. The relevant question is whether that general knowledge is sufficient for this specific data.

We load the call volume data with the same train-test split used in previous exercises. We import Chronos2Model from darts.models and initialize the small bolt variant, which is sized for consumer hardware. We call predict with one hundred samples for uncertainty estimation. There is no fit step. The model recognizes the pattern from its pretraining.

If the import fails because optional dependencies are not installed, we fall back to DartsARIMA with order (2,1,1). This fallback ensures the code runs regardless of the environment.

A single forecast can be anomalous. We run historical_forecasts starting at the 75 percent mark with a twelve-month horizon and a three-month stride. This advances the training window through history, generating forecasts at multiple points. We average the result across windows and compute MAE, RMSE, and MAPE.

The plot shows the full actuals, the backtest, and the zero-shot forecast. Where Chronos-2 tracks the actuals closely, the general knowledge is sufficient. Where it diverges, the specific patterns in the data differ from what the foundation model learned. That divergence indicates when to use a foundation model and when to fall back to a classical model trained on the data directly.
