import pandas as pd


cellar = pd.read_csv("basics/wine_cellar_inventory.csv")

''' Groupwise analysis:
Groupwise analysis is a data analysis technique where you split a dataset into 
separate subsets based on shared categories or values, apply a calculation 
(like sum, average, or count) to each subset independently, and then combine 
the results to compare patterns across groups.
'''

# value_counts() method is a shortcut to this current opertion
points_freq_group = cellar.groupby('points').points.count()
print("count of each point group : ")
print(points_freq_group)

winery_group = cellar.groupby('winery').size()
# (or)
# winery_group = cellar.groupby('winery').winery.count()
print("\nGroup of winery frequency : ")
print(winery_group)

# returns the min price at each point 
''' E.g. if we have several wines with points 85 among them
cheapest wine is 190 then it picks 190 price wine for points 85 (85 --> 190) '''
price_points_group = cellar.groupby('points').price.min()
print("\nMinimum price of wine at each point group : ")
print(price_points_group)

# winery --> A winery is a building, facility, or business that makes wine
# first wine reviewed --> special bottles/products made by those companies
first_wine_group = cellar.groupby('winery').apply(lambda df : df.title.iloc[0])
print("\ngroup of name of the first wine reviewed from each winery in the dataset:")
print(first_wine_group)

# top wines (sorted by points) group with country and province columns
top_wines_group = cellar.groupby(['country', 'province']).apply(lambda df : 
                                                                df.points.loc[df.points.idxmax()])
print("\nGroup of Columns Country and Province for top wines : ")
print(top_wines_group)

# agg() --> returns a summary of a list of data for a dataFrame
country_group = cellar.groupby(['country']).price.agg([len,min,max])
print("\nGroup for length, minimum and maximum prices of each country : ")
print(country_group)

''' Multi-indexes:
A MultiIndex (also called a hierarchical index) is an index in Pandas 
that has two or more levels of labels instead of just one, allowing you
to organize and look up data using a hierarchy of categories—like folders 
inside folders.
'''
# the below variable consists the length of description based on country and province columns
countries_reviewed = cellar.groupby(['country', 'province']).description.agg([len])
print("\nDisplaying the length of description for country and province columns : ")
print(countries_reviewed)

# as we grouped countries_reviewed with two columns it's index became a multi-index
# E.g. countries_reviewed.index[0] --> ('Argentina', 'Mendoza Province')
mi = countries_reviewed.index
print("Elements of countries_reviewed : \n", mi)
print("Tuple inside a element of counties_reviwed : ",mi[0])
print("Type of countries_reviewed : ", type(mi))
print("Type of a element inside countries_reviwed : ",type(mi[0]))

# Multi-index values --> DataFrame
countries_reviewed = countries_reviewed.reset_index()
print("\nConverted Single index data : ")
print(countries_reviewed)

''' Sorting:
Arranging the rows of a DataFrame or Series into a specific order—such as lowest 
to highest (ascending), highest to lowest (descending), or alphabetical order—based 
on either the values inside a column or the row index labels.
'''

print("\nSorted countries_reviewed data with respect to length : ")
# sorts values by len column
# sort_values() --> default is ascending sort
print(countries_reviewed.sort_values(by='len'))

print("\nSorted countries_reviewed data with respect to length (Descending) : ")
countries_reviewed = countries_reviewed.sort_values(by='len', ascending=False)
print(countries_reviewed)

countries_reviewed = countries_reviewed.sort_index() # default for single index cases
print("\nIndex Sorted countries_reviwed data : ")
print(countries_reviewed)

print("\nSorted Values by country and len column for countries_reviewed data : ")
# first element in the list of sorting gets more priority then the second one
print(countries_reviewed.sort_values(by=['country', 'len']))

''' Question:
What is the best wine I can buy for a given amount of money? Create a Series whose 
index is wine prices and whose values is the maximum number of points a wine costing 
that much was given in a review. Sort the values by price, ascending (so that 4.0 
dollars is at the top and 3300.0 dollars is at the bottom).
'''

best_rating_per_price = cellar.groupby('price')['points'].max().sort_index()
# breakdown :
# grouped = cellar.groupby('price') # 1) groups all the prices
# points_per_price = grouped['points'] # 2) select points for each price
# max_points = points_per_price.max() # 3) find the max value for each price
# best_ratings_per_price = max_points.sort_index() # 4) sort them by index

print("\nGroup of best points for each price : ")
print(best_rating_per_price)

''' Question:
What are the minimum and maximum prices for each variety of wine? 
Create a DataFrame whose index is the variety category from the dataset
and whose values are the min and max values thereof.
'''

price_extremes = cellar.groupby('variety')['price'].agg(['min','max'])
# (or)
# price_extremes = cellar.groupby('variety').price.agg(['min','max'])
print("\nGroup of variety with min and max prices : ")
print(price_extremes)

''' Question:
What are the most expensive wine varieties? Create a variable sorted_varieties 
containing a copy of the dataframe from the previous question where varieties 
are sorted in descending order based on minimum price,
then on maximum price (to break ties).
'''

sorted_varieties = price_extremes.sort_values(by=['min','max'], ascending=False)
print("\nSorted price extremes in descending order : ")
print(sorted_varieties)

''' Question :
Create a Series whose index is reviewers and whose values is the average 
review score given out by that reviewer. 
Hint: you will need the taster_name and points columns.
'''

reviewer_mean_ratings = cellar.groupby('taster_name')['points'].mean()
# (or)
# reviewer_mean_ratings = cellar.groupby('taster_name').points.mean()
print("\nGroup of reviewers with average points : ")
print(reviewer_mean_ratings)

''' Question:
What combination of countries and varieties are most common? 
Create a Series whose index is a MultiIndexof {country, variety} 
pairs. For example, a pinot noir produced in the US should map 
to {"US", "Pinot Noir"}. Sort the values in the Series in descending 
order based on wine count.
'''

country_variety_counts = cellar.groupby(['country','variety']).size().sort_values(ascending=False)
# (or)
# country_variety_counts = cellar.groupby(['country','variety']).variety.count().sort_values(ascending=False)
print("\nDisplaying country,variety columns in descending order of each variety count : ")
print(country_variety_counts)