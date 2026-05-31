Solution: Time-Series Modeling with statsmodels

Choosing between model specifications is not about guessing. It is about forming a hypothesis from the data and then letting the metrics tell you whether that hypothesis was worth the extra complexity.

In this solution we use monthly airline passenger counts to see how that process works in practice. We load the data, split chronologically, and hold out the last twelve months for testing. Before fitting anything, we inspect the autocorrelation and partial autocorrelation plots of the training series. The ACF decays slowly with a pronounced spike at lag twelve, which is the signature of annual seasonality. The PACF drops off after the first lag, suggesting an autoregressive term of order one.

With those visual clues in mind, we build four candidates. Candidate 1 is a plain ARIMA with two autoregressive terms, one difference, and one moving-average term. It has no seasonal component, so it treats the summer and winter peaks as unpredictable noise. Candidate 2 is a SARIMAX with a seasonal component at lag twelve. Candidate 3 adds an extra autoregressive term, and Candidate 4 adds an extra moving-average term, to test whether more parameters improve the fit enough to justify themselves.

The comparison table makes the winner obvious. Candidate 2 posts the lowest AIC and the lowest test-set MAPE. Candidates 3 and 4 actually score worse on AIC despite the extra terms, which means those terms do not earn their keep. Candidate 1 trails on every metric.

The forecast plot confirms the numbers. Candidate 1 projects a nearly flat trend with the widest uncertainty bands of the group because it has no seasonal term to absorb the annual variation. Candidates 2 through 4 all reproduce the seasonal shape, but Candidate 2 hugs the actuals most closely.

When we overlay the prediction intervals for Candidate 1 and Candidate 2, the practical difference is stark. Candidate 1 needs bands roughly twice as wide to cover the unmodeled seasonality. Candidate 2 assigns that variation to the seasonal component, which tightens the intervals and produces a more useful forecast for operations planning.

We recommend Candidate 2, the SARIMAX model with a seasonal component at lag twelve. The autocorrelation plots suggested seasonality and a single autoregressive term, and every metric we checked confirms that this is the specification that best balances accuracy and parsimony.
