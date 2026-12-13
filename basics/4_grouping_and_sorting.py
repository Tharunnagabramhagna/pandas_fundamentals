import pandas as pd


cellar = pd.read_csv("basics/wine_cellar_inventory.csv")

# Groupwise analysis 

# shortcut to value_counts() method
points_freq_group = cellar.groupby('points').points.count()
print("count of each point group : ")
print(points_freq_group)

price_points_group = cellar.groupby('points').price.min()
print("\nMinimum price and points group : ")
print(price_points_group)

first_wine_group = cellar.groupby('winery').apply(lambda df : df.title.iloc[0])
print("\ngroup of name of the first wine reviewed from each winery in the dataset:")
print(first_wine_group)

