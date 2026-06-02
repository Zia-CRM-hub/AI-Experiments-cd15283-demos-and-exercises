Demo: Forecasting in Spreadsheets

We're using a bakery's daily sales data to show what spreadsheet forecasting can and can't do. While more advanced tools are necessary for more thorough evaluations, someetimes the right choice in a business context is the one that is communicated fastest. if you're working with others in your business, chances are theyll be a lot more comfortable with a tool like excel or google sheets than with a csv file you send them. communicating quickly with these stakeholders by using the same tools as them makes your results much more accessible and likely to be used in decision-making. when these business leaders can't see things for themselves and understand them at some level, misunderstandings are more common and doubt about the trustworthiness of any forecast can result in more uninformed decisions because the time wasn't taken to ensure the recommendations were made available to those who needed it. 

we start with 731 days of bakery sales and ask what spreadsheet functions can do. the naive forecast copies the last observed value forward for two weeks. the result is a flat line that ignores trend, seasonality, and day-of-week effects entirely.

the moving average is more stable because averaging over a full weekly cycle smooths out day-to-day noise. a 7-day window stays responsive to recent changes; a 30-day window lags further behind because older days dilute anything that happened last week. but both still project forward as a single flat number.

TREND fits a straight line through all 731 days. the slope is positive — roughly one-fifth of a loaf per day — which is enough signal to plan capacity expansion. yet the forecast cannot bend. it cannot capture the Saturday bump, which is roughly twenty percent higher than Monday, or any curvature in the growth trajectory.

when we chart the last ninety days of actuals alongside all three projections, the gap is obvious. the real sales rise and fall in a weekly rhythm. every forecast is flat or linear. none of them can tell the owner to bake more on Saturdays. capturing weekly seasonality requires decomposition or a seasonal model.
