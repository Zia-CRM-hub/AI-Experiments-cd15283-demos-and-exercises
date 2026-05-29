Solution: Time-Series Modeling with statsmodels

We use monthly airline passenger counts to test whether the extra complexity of a seasonal model pays off.

The plain ARIMA model cannot see the annual cycle, so it absorbs the seasonal peaks into the error term. The prediction intervals spread wide to cover that unmodeled variation. The seasonal model recognizes the twelve-month pattern and assigns it to the seasonal component instead of the noise.

AIC and BIC drop substantially for the seasonal model, confirming the extra parameters earned their keep. The average interval width narrows by roughly half, which is the practical payoff: the forecast is both more accurate and less uncertain.

On the plot, the plain model projects a flat trend with wide bands that miss every seasonal peak. The seasonal model tracks the actual peaks and troughs through the test year.
