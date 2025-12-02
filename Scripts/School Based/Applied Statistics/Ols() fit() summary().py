#The ols() function performs ordinary linear regression, and the fit() function fits the data to the regression line. These functions require the statsmodels.formula.api library to be imported. ols() takes two parameters. The first parameter is in the form 'Y ~ X', where Y is the response variable and X is the predictor variable. The second parameter is the dataset that contains the variables.

#The summary() function returns a summary including estimates for the parameters, t-statistics, p-values, and confidence intervals.

#All of the above functions require the statsmodels.formula.api library to be imported.


import pandas as pd
import statsmodels.formula.api as smf
scores = pd.read_csv('http://data-analytics.zybooks.com/ExamScores.csv')

model = smf.ols('Exam4 ~ Exam2', scores).fit()
print(model.summary())

#-------------------------------------------------------------

#The Disease dataset is a record of disease marker levels and treatment times for 12 patients. Y = Disease is the response variable that measures the level of the disease marker and X = Time is the predictor variable that gives the treatment time in months for each patient. A researcher claims that a linear relationship exists between disease marker levels and treatment times.

import pandas as pd
import statsmodels.formula.api as smf
df = pd.read_csv('http://data-analytics.zybooks.com/Disease.csv')

model = smf.ols('Disease ~ Time', df).fit()
print(model.summary())

# warning appears because the sample size is less than 20