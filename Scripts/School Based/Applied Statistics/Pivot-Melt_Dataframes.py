#PIVOTING!!!! 
#The command used to pivot the data frame named df
# pd.pivot(df, index = "Date", columns = "Student", values= "Score")


# Creates a data frame
#df = pd.DataFrame({
#...                     
#...                    'Student': {0: "Michael", 1: "Arushi", 2: "Roberta", 
#...                     3: "Michael", 4: "Arushi", 5: "Roberta"},
#...                    'Score': {0: 90, 1: 98, 2: 92, 3: 90, 4: 98, 5: 92}, 
#...                    'Date': {0: "2018-01-03", 1: "2018-01-03", 2: "2018-01-03", 3: "2018-01-13", 
#...                     4: "2018-01-13", 5: "2018-01-13"}}, 
#...                     columns=['Date','Student','Score'])


#The output pivot() command condenses the dataframe.





#-------------------------------------------------------------

#MELTING!!!!
#pd.melt(df, id_vars = "Student", var_name = "Test", value_vars = ["SAT", "ACT"], value_name = "Scores")


#Creates a dataset frame
#df = pd.DataFrame({'Student': {0: "Michael", 1: "Arushi", 2: "Roberta"},
#...                    'SAT': {0: 1480, 1: 1520, 2: 1460}, 
#...                    'ACT': {0: 34, 1: 32, 2: 32}}, 
#...                     columns=['Student','SAT','ACT'])


#The output melt() command expands the dataframe.



