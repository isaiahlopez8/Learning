
#STRIP PLOT BELOW
#=================================================================

# loads the necessary libraries
#import matplotlib.pyplot as plt
#import seaborn as sns
#import numpy as np

# loads the titanic dataset
#titanic = sns.load_dataset("titanic")

# title
#plt.title('Fares paid by passengers of the Titanic by deck', fontsize=20)

# plot
#sns.stripplot(x="deck", y="fare", data=titanic);

# saves the image
#plt.savefig("titanicstripplot.png")

# shows the image
#plt.show()

#!!!!!!To make the plot above into a jitter Plot, jitter must be set to True. Like below.
# sns.stripplot(x="deck", y="fare", jitter= True, data=titanic);


#=================================================================
#SWARM PLOT BELOW

# loads the necessary libraries
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# loads the titanic dataset
titanic = sns.load_dataset("titanic")

# title
plt.title('Fares paid by passengers of the Titanic by deck', fontsize=20)

# plot
sns.swarmplot(x="deck", y="fare", hue = "sex", data=titanic);

# saves the image
plt.savefig("titanicswarmplot.png")

# shows the image
plt.show()