#The norm.interval() function is used to find a confidence interval for a normally distributed variable. The function takes the desired confidence level, the sample mean, and the standard error as parameters.
import pandas as pd
import scipy.stats as st
import math
print(st.norm.interval(0.95, 0, 1))


#--------------------------------------------------------------

#A confidence interval can also be calculated from raw data. The following example imports data from ExamScores.csv into a DataFrame, calculates the sample mean, calculates the standard error based on a given population standard deviation, and calculates the 99% confidence interval.

scores = pd.read_csv('http://data-analytics.zybooks.com/ExamScores.csv')
sigma = 2.5
mean = scores['Exam1'].mean()
stderr = sigma/math.sqrt(len(scores['Exam1']))
print(st.norm.interval(0.99, mean, stderr))


#--------------------------------------------------------------

#The norm.interval() function can also be used to find the confidence interval for population proportion. In the following example, the standard error is calculated from the number of samples and the proportion given in a data summary and the result is used as input in the norm.interval() function.


# In a survey of 1200 randomly selected registered voters, 
# 348 were in favor of banning public smoking. Find the 95% 
# conﬁdence interval for the proportion of voters in favor 
# of banning public smoking.

import scipy.stats as st

# Let n be the number of voters surveyed.
n = 1200

# Let p be the proportion of voters that voted in favor
p = 348.0/1200.0

# The standard error is sqrt(p * (1-p)/n)
stderr = (p * (1 - p)/n) ** 0.5

print(st.norm.interval(0.95, p, stderr))

#--------------------------------------------------------------

#A confidence interval can also be calculated from raw data. The following example imports data from ExamScores.csv into a DataFrame, filters based on a minimum score, and finds the confidence interval.


# In the Exam Scores data set, find a 99% confidence interval
# for the proportion of students who scores more than 90 in Exam 1.

import pandas as pd
import scipy.stats as st
scores = pd.read_csv('http://data-analytics.zybooks.com/ExamScores.csv')

# Let n be the number of students who took Exam 1.
n = scores[['Exam1']].count()

# Let x be the total of all Exam 1 scores greater than 90
x = (scores[['Exam1']] > 90).values.sum()

# Let p be x/n, the proportion of all students that scored over 90 on Exam 1
# Multiplying by 1.0 is needed for correct floating point arithmetic
p = x/n*1.0

# The standard error is sqrt(p * (1-p)/n)
stderr = (p * (1 - p)/n) ** 0.5

print(st.norm.interval(0.99, p, stderr))
