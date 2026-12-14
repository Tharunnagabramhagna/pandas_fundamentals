import pandas as pd

table = pd.DataFrame({'Items': ['Pasta', 'Almonds'], 'Prices': [101.09, 850.82]},
                     index=['Product-1', 'Product-2'])
# convert a dataframe to .csv file
table.to_csv("basics/shopping_items.csv")

# Read the .csv file
df = pd.read_csv("basics/shopping_items.csv", index_col=0)
print("\ntable3 csv data : ")
print(df.head())

# assigning way
print("\nAssigning operation on displaying a Column : ")
print(df.Items)

# indexing way
print("\nIndexing operation on displaying a Column : ")
print(df['Prices'])

print("\nUsing Indexing operation to display items in Column-Items : ")
print(df['Items']['Product-1'])
print(df['Items']['Product-2'])

# From the above results we can say that, "n number of Series leads to a DataFrame"

# Index-Based selection
print("\n--Index-Based Selection--\n")
# iloc[index] --> index based selecting operation
# iloc indexes exclusively
# both loc and iloc are row-first column-second methods
school1 = pd.DataFrame({'Id': [345, 576, 699], 'Name': [
    'Abhi', 'Bhargav', 'Tharun']})

print("\nDisplaying Student details in index-0 (using iloc) : ")
print(school1.iloc[0])

print("\nDisplaying all the ID's of students : ")
print(school1.iloc[:, 0])  # select 1st column in all rows

print("\nDisplaying first 2 students ID's : ")
print(school1.iloc[:2, 0])  # select 1st column from the first 2 rows

print("\nDisplaying last 2 students ID's (in the form of list) : ")
print(school1.iloc[[1, 2], 0])

print("\nDisplaying the school1 table (with -ve indexing) : ")
print(school1.iloc[-3:])  # select the last 3 rows from the dataframe

# Label-Based selection
# General syntax : table.loc[row_index, 'column_name']
# loc indexes inclusively
print("\n--Label-Based Selection--\n")

office1 = pd.DataFrame(
    {'ID': [2893, 2894, 2895], 'Name': ['Rocky', 'Abhi', 'Jayanth']})

print("Displaying ID of Rocky :", end=" ")
print(office1.loc[0, 'ID'])

print("\nDisplaying the office table (using loc) : ")
print(office1.loc[:, ['ID', 'Name']])

print("\nManulpating the index, new office data : ")
office1["S.No"] = [0, 1, 2]  # Add a new Column to office
office1 = office1.set_index("S.No")  # set it's name as "S.No"
# (or)
# office1.index.name = "S.No" # simple use
print(office1)

fruits1 = pd.DataFrame({'price_per_kg': [120, 130, 140, 150],
                        'stock_kg': [20, 26, 24, 20]},
                       index=['Apples', 'Mango', 'Potates', 'Oranges'])

print("\nDisplaying the data of top 2 fruits in market : ")
print(fruits1.loc['Apples': 'Mango'])  # prints all data from apples to mango

# Conditional Selection
print("\n--Conditional Selection--\n")

fd1 = pd.read_csv("basics/wine_reviews.csv", index_col = 0)

print("\nDisplaying the data related to US in wine_reviews file : ")
print(fd1.loc[fd1.country == 'US']) # prints the data of canada country

print("\nDisplaying the Top Wines in France from wine_reviews file : ")
print(fd1.loc[(fd1.country == 'France') & (fd1.points >= 90)])

print("\nDisplaying Top Wines which are either from italy or have above 90 points : ")
print(fd1.loc[(fd1.country == 'Italy') | (fd1.points >= 90)])

print("\nDisplaying Wines from countries Germany and Spain : ")
# .isin --> in-bulit method (displays the whole data of mentioned item)
print(fd1.loc[fd1.country.isin(['Germany', 'Spain'])])

print("\nDisplaying the data with not null price tag : ")
print(fd1.loc[fd1.price.notnull()])

print("\nDisplaying the data with null price tag : ")
print(fd1.loc[fd1.price.isnull()])

# Assigning data 
print("\n--Assigning data--\n")

bag1 = pd.DataFrame({'Items' : ['Pen', 'Charger', 'Laptop'], 'Qty' : [2, 2, 1]})
print("\nbag1 Data : ")
print(bag1)

# creates a new column with same data in all rows
bag1['Owner'] = 'Tharun' 
print("\nModified bag1 Data (1) : ")
print(bag1)

# Assigns descending numbers across the rows of bag1's new column
bag1['index_backwards'] = range(len(bag1), 0, -1)
print("\nModified bag1 Data (2) : ")
print(bag1)

fd1['critic'] = 'everyone'
print("\nNewly added column in wine_reviwes file : ")
print(fd1['critic'])
print("\nModified wine_reviews file : ")
print(fd1)

fd1.to_csv("basics/wine_reviews.csv") # Updates the data to csv file