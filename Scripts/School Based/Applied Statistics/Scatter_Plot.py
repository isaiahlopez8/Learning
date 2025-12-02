#BASIC EXAMPLE BELOW
#This example uses a manuelly input array as shown on
#line 11 & 12

# loads the necessary libraries
#import matplotlib.pyplot as plt
#import seaborn as sns
#import numpy as np

# creates the data points
#x = np.array([0, 5, 3, 4, 7, 8, 10])
#y = np.array([5, 2, 5, 15, 27, 15, 31])

# plot
#sns.regplot(x, ycle, ci=None)

# saves the image
#plt.savefig("scatterplot.png")

# shows the image
#plt.show()

#====================================================
#The example below is using a provided dataset called
#"iris" that is inside the seaborn import. 

# loads the necessary modules
import matplotlib.pyplot as plt
import seaborn as sns

# loads the iris data set
df = sns.load_dataset("iris")

# title
plt.title('Petal length and width of iris', fontsize=20)

# plot
sns.regplot(x=df["petal_length"], y=df["petal_width"], fit_reg=False)

# saves the image
plt.savefig("irisscatterplot.png")

# shows the image
plt.show()

