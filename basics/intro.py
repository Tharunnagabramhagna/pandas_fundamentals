'''
Pandas is an open-source Python library used for working with structured data,
providing fast, flexible tools to clean, organize, manipulate, and analyze data 
in table-like formats (such as spreadsheets or SQL tables).
'''

'''
GENERAL INFORMATION ABOUT PANDAS :
1. Core Data Structures: Uses Series (1D labeled arrays) and DataFrames 
(2D tables with labeled rows and columns) to organize structured data cleanly.

2. Data Cleaning & Preparation: Simplifies handling missing values, removing duplicates, 
filtering rows, and converting data types.

3. Easy File Handling: Reads from and writes to multiple file formats effortlessly, 
including CSV, Excel, JSON, and SQL databases.

4. Data Manipulation & Aggregation: Supports powerful operations like sorting, 
grouping (groupby), merging, and reshaping datasets with minimal code.

5. High Performance: Built on top of NumPy, enabling fast, vectorized computations 
on large datasets.
'''

'''
DataFrame
A DataFrame is a table. It contains an array of individual entries, each of which has 
a certain value. Each entry corresponds to a row (or record) and a column.
'''

import pandas as pd

# syntax : pd.DataFrame({'COLUMN_NAME' : [data1, data2, ...]})

print("\n--DataFrame Concept--\n")
print("Table-1")
table1 = pd.DataFrame({'IQ' : 90, 'CGPA' : [8.7, 9.8]})
print(table1)

print("\nTable-2")
table2 = pd.DataFrame({'Bob': ['I am sentry', 'I am afraid of my own powers!😅'],
                       'Reed': ['I love sue', 'Answer me Victor..!']})
print(table2)

# DataFrame contains of columns labels and row labels
# column labels are constructed with the help of dictionary concept
# row labels are constructed automatically starting from 0,1,2,3,...
# row label in pandas is called as a Index.
# To assign values for the row labels we need to use a index parameter in the constructor.

print("\nTable-3")
table3 = pd.DataFrame({'Items': ['Potatoes', 'Cheese'],
                       'Prices': [28.70, 480.69]}, index=['Product-A', 'Product-B'])
print(table3)
print("\n")

'''
Series
A Series, by contrast, is a sequence of data values. If a DataFrame is a table, 
a Series is a list. 
'''

print("\n--Series Concept--\n")
# syntax : pd.Series([value1, value2, ....])

print("List-1")
list1 = pd.Series([10, 20, 30, 40, 50])
print(list1)

# Series also have a default row labels feature 
# To set row labels we can use the same method as in the DataFrame
# Series has only one column named as "name"

print("\nList-2")
list2 = pd.Series([130.78, 137.27, 142.25, 145.09], 
                  index = ['Year-2022','Year-2023','Year-2024','Year-2025'],
                  name = 'Yearly Country Budget')
print(list2)

print("\n--Operating CSV Files--\n")
# CSV --> "Comma-Seperated Values" 
# CSV Files contains of data that are seperated by commas

# read_csv --> Load the CSV file
# syntax : read_csv("path_to_csv_file")
df = pd.read_csv("basics/student_data.csv")

print("df data:\n")
print(df.shape) # checks rows and columns

# Display the first 5 rows
print(df.head())

# index_col --> stores which column should be the index of the data
print("\ndf_clean data:\n")
df_clean = pd.read_csv("basics/student_data.csv", index_col = 0)
print(df_clean.head())