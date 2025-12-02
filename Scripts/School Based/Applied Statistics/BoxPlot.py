# loads the necessary libraries
#import matplotlib.pyplot as plt
#import seaborn as sns
#import pandas as pd

# loads the ExamScores dataset
#scores = pd.read_csv('http://data-analytics.zybooks.com/ExamScores.csv')

# transforms the data
#df = pd.melt(scores, value_name = "Score", var_name = "Exam")

# plot
#Can add "whis=100" after "data=df" to add outliers to the full graph. Otherwise it will show dots as outliers.
#sns.boxplot(x="Exam", y="Score", data=df);

# saves the image
#plt.savefig("Examsboxplots.png")

# shows the image
#plt.show()


#===============================================================
#Another BoxPlot Example

#import seaborn as sns
#import pandas as pd
#import matplotlib.pyplot as plt

# reads the mtcars.csv file into a dataframe called mtcars
#mtcars = pd.read_csv("https://s3-us-west-2.amazonaws.com/data-analytics.zybooks.com/mtcars.csv")

# prints the first few lines of mtcars
#print(mtcars.head())

# prints the five-number summary of the wt column of mtcars
#print(mtcars.wt.describe())

# prints a box plot of the wt column of mtcars
#sns.boxplot(y = mtcars.wt, width = 0.10)

# saves the image
#plt.savefig("carsboxplot.png")

#================================================================


