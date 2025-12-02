#The t.interval() function is used to find a confidence interval for a variable with a t-distribution. The function takes the desired confidence level, the degrees of freedom, the mean, and the standard error as parameters.

#In the following example, the degrees of freedom and standard error are calculated from the number of samples and the standard deviation given in a data summary.

import scipy.stats as st

n = 100

# Degrees of freedom is number of samples minus 1
df = n - 1

mean = 219

# The standard error is standard deviation/sqrt(number of samples)
stderr = 35.0/(n ** 0.5)

print(st.t.interval(0.95, df, mean, stderr))

#--------------------------------------------------------------


#A confidence interval can also be calculated from raw data. The following example imports data from ExamScores.csv into a DataFrame and finds the confidence interval.


import pandas as pd
import scipy.stats as st
scores = pd.read_csv('http://data-analytics.zybooks.com/ExamScores.csv')

# Let n be the number of students who took Exam 1.
n = scores[['Exam1']].count()

# Degrees of freedom is number of samples minus 1
df = n - 1

# The mean of Exam1 scores are obtained
mean = scores[['Exam1']].mean()

# The standard error is standard deviation/sqrt(number of samples)
stdev = scores[['Exam1']].std()
stderr = stdev/(n ** 0.5)

print(st.t.interval(0.95, df, mean, stderr))
