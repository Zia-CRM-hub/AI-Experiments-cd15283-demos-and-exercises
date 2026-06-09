Solution: Prophet as an Auto-Tuned Classical Model

An auto-tuned model is only useful if the analyst can trust its defaults. In this solution we test whether Prophet's out-of-the-box configuration is good enough, or whether adding a regressor or changing the seasonality mode produces a meaningfully better forecast.

We load the retail sales data, split at the end of 2023, and build four candidates. The first is Prophet with yearly seasonality enabled and nothing else. The second adds average temperature as a regressor. The third switches to multiplicative seasonality. The fourth combines the regressor and multiplicative seasonality.

The comparison table shows that the temperature regressor improves both MAE and MAPE across the board. The default configuration captures the broad seasonal shape but misses some of the within-month variation that temperature explains. Multiplicative seasonality does not help for this data, which tells us the amplitude of the seasonal wave is stable rather than growing with the trend.

The zoomed test-period plot makes the differences visible. We use solid, dashed, dotted, and dash-dot lines so the viewer can distinguish all four configurations at a glance. The default and multiplicative configs drift from the actuals during temperature swings. The two configurations with temperature stay closer, especially in the shoulder months where temperature deviates from its seasonal average.

The monthly error bar plot drives the point home. Each bar shows how far off a given configuration was in a specific month. The temperature configurations produce shorter bars in almost every month, which means the improvement is consistent rather than concentrated in a single outlier.
jfc 
We recommend the configuration with yearly seasonality and the temperature regressor, using additive seasonality. The regressor improves accuracy at no cost to interpretability, and the component plot gives the business stakeholder a concrete story about what drives the forecast. Multiplicative seasonality adds complexity without a corresponding improvement in fit, so we leave it out.
