Solution: Running Time-Series Diagnostics in Python

The demo checked whether residuals were white noise using autocorrelation plots and the Ljung-Box test. Here we tackle a different diagnostic question: whether the residuals are normally distributed and whether the model's prediction intervals can be trusted.

We load the electricity demand series and split it into a training period of seventy-two months and a holdout period of twenty-four months. We fit ARIMA(2,1,1) on the training data and keep the test set untouched so we can evaluate out-of-sample interval coverage honestly.

The histogram of residuals is roughly bell-shaped but has heavier tails than a perfect normal. The Q-Q plot shows the same thing: most points follow the diagonal, but the extremes deviate upward and downward. That visual evidence already suggests the residuals are not perfectly normal.

We confirm with the Shapiro-Wilk test. The p-value is 0.0034, so we reject normality. For this dataset, the ARIMA residuals deviate from the normal distribution that the model assumes when it builds prediction intervals.

Because the residuals are non-normal, the analytic prediction intervals from the model may not achieve their stated coverage on the holdout set. We check by forecasting the twenty-four test months and pulling the model's built-in 95 percent confidence bands. Only 87.5 percent of the actual test observations fall inside those parametric bands. Three out of twenty-four points land outside, which is too many for a 95 percent interval.

To fix this, we generate bootstrap intervals. We resample the training residuals with replacement, add them back to the forecast mean, and repeat two thousand times. The 2.5th and 97.5th percentiles of those simulated paths give us empirical 95 percent intervals.

When we check coverage on the same holdout set, 100 percent of the actual observations fall inside the bootstrap bands. The plot shows the actual demand staying inside the bootstrap intervals throughout the entire test period, while the parametric bands miss three points because they are too narrow on the tails.

The Shapiro-Wilk result tells us the residuals are non-normal, and the coverage comparison proves that the analytic intervals suffer for it. The parametric bands fail to cover the data at the promised rate, while the bootstrap bands fix the problem by respecting the true shape of the errors. For production planning, always run this check before you hand prediction intervals to management.
