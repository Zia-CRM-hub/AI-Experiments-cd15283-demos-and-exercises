Solution: Tuning a Foundation Model


In this exercise we load call volume data and run a hyperparameter grid sweep on Chronos-2. The data runs six hundred months, four hundred eighty for training and one hundred twenty for testing.

We define a grid of six combinations: input_chunk_length at twelve, forty-eight, and one hundred twenty, crossed with output_chunk_length at six and twelve. For each pair we fit Chronos-2

The grid shows two patterns. First, input_chunk_length dominates. With only twelve months of history both output lengths fail: six gives nineteen point two, twelve gives sixty-three point seven. At forty-eight months history the errors drop to thirteen point four and twelve point two. At one hundred twenty months input the best score is nine point nine at output_chunk_length twelve.

Second, output_chunk_length matters only once the input is long enough. At one hundred twenty months input, six outputs score fourteen point one and twelve outputs score nine point nine. Six performs worse because the model must autoregress through twenty individual prediction windows to reach one hundred twenty months, compounding error.

The best configuration is input_chunk_length one hundred twenty and output_chunk_length twelve with an MAE of nine point nine. We compare this to baselines: plain ARIMA at twenty-three point three, seasonal naive at nineteen point three, and SARIMA at nine point four. The tuned foundation model nearly matches the best statistical model without any domain-specific configuration.

We check whether error accumulates over the horizon. Rolling cumulative MAE at twelve months is eleven point two for SARIMA and ten point four for Chronos. At thirty-six months it is nine point eight and nine point three. At sixty months nine point eight and nine point two. At one hundred twenty months nine point four and nine point nine. Both models are stable; error does not blow up at longer horizons.

A simple average of SARIMA and Chronos forecasts scores nine point two MAE, beating both individual models. Because the two models make different errors, the ensemble gains from diversification.

Residual diagnostics show lag-one autocorrelation of minus zero point zero two four for SARIMA and zero point zero seven three for Chronos. Both are near zero, meaning neither model has left exploitable structure in the residuals.

The heatmap plots MAE by input and output length. The top row is dark red — twelve months of history is catastrophically insufficient. The bottom row is yellow-green — one hundred twenty months of history gives the best results. The optimal cell is distinctly the lightest shade in the grid.

The one hundred twenty month forecast plot overlays actuals in black, SARIMA in blue dashed, and the best Chronos configuration in orange dash-dot. Both models track the seasonal peaks and the upward trend across the full test period.
