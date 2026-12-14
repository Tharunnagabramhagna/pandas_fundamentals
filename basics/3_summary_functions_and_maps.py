import pandas as pd

""" Summary functions:
Summary functions in Pandas are built-in methods that condense a large dataset or column into 
simple, meaningful insights—such as averages, totals, counts, unique values, or overall 
statistical overviews—so you can quickly understand your data at a glance.
"""

cellar = pd.read_csv("basics/wine_cellar_inventory.csv", index_col=0)

print("\n--Summary Functions--\n")

print("Displaying the Describe method ouput for numerical data : ")
print(cellar.price.describe())

print("\nDisplaying the Describe method ouput for character data : ")
print(cellar.taster_name.describe())

print("\nAverage Mean of wine's point column : ", cellar.points.mean())
print("\nMedian of wine's point column : ", cellar.points.median())

# both unique() and value_counts() returns a series datatype values
# unique() --> avoids duplicate values
# value_counts() --> return the freq of particular item in the dataset

print("\nList of unique values in taster_name column : ",
      cellar.taster_name.unique())
print("\nList of countries inside wine dataset : ", cellar.country.unique())

print("\nList of occurence of values in taster_name column : \n")
print(cellar.taster_name.value_counts())

""" Maps:
A map is a term, borrowed from mathematics, for a function that takes one set 
of values and "maps" them to another set of values.
"""
cellar_mean = cellar.points.mean()
print("\nDisplaying the mean average of each point in points column (using map) : ")
print(cellar.points.map(lambda p: p - cellar_mean))
# (or)
# print(cellar.points - cellar.points.mean()) # without .map()


def remean_points(row):
    # curr_row - row_mean
    row.points = row.points - cellar_mean
    return row  # returns the modified row


# axis = 'column' --> changes the element in that particular column horizontally
remeaned_cellar = cellar.apply(remean_points, axis='columns')
print("\nDisplaying the mean average of each point in points column (using apply) : ")
print(remeaned_cellar.points)

print("\nDisplaying the country and variety rows together : ")
print(cellar.country + " - " + cellar.variety)

# Question) Find the best wine with maximum points-to-price ratio

#  idxmax() --> finds the max value index
bargain_idx = (cellar.points / cellar.price).idxmax()
bargain_wine = cellar.loc[bargain_idx, 'title']
print("\nTitle of the best bargain Wine in the cellar Dataset : ", bargain_wine)


''' Question:
We'd like to host these wine reviews on our website, but a rating system ranging
from 80 to 100 points is too hard to understand - we'd like to translate 
them into simple star ratings. A score of 95 or higher counts as 3 stars, 
a score of at least 85 but less than 95 is 2 stars. Any other score is 1 star.
Also, the Canadian Vintners Association bought a lot of ads on the site, so any wines from 
Canada should automatically get 3 stars, regardless of points.
Create a series star_ratings with the number of stars corresponding to 
each review in the dataset.
'''


def stars(row):
    if (row.country == 'Canada'):
        return 3
    elif (row.points >= 95):
        return 3
    elif (row.points >= 85):  # automatically becomes less than 95
        return 2
    else:
        return 1


star_ratings = cellar.apply(stars, axis='columns')
cellar['star_ratings'] = star_ratings
print("\nNew Star ratings column for cellar wine dataset :")
print(star_ratings)

print("\nModified Cellar Dataset : ")
print(cellar)

# Insert the star_ratings column in the dataset
cellar.to_csv("basics/wine_cellar_inventory.csv")


''' Question:
There are only so many words you can use when describing a bottle of wine. 
Is a wine more likely to be "tropical" or "fruity"? Create a Series descriptor_counts 
counting how many times each of these two words appears in the description column in 
the dataset. (For simplicity, let's ignore the capitalized versions of these words.)
'''

# selects the description and maps it with tropical word and add their count as sum
n_tropical = cellar.description.map(lambda desc : "tropical" in desc).sum()
# selects the description and maps it with fruity word and add their count as sum
n_fruity = cellar.description.map(lambda desc : "fruity" in desc).sum()
description_counts = pd.Series([n_tropical, n_fruity], index=['tropical', 'fruity'])

print("\nNew Description counts column on cellar wine dataset : ")
print(description_counts)