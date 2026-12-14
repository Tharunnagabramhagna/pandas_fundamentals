import pandas as pd

reviews = pd.read_csv("basics/game_reviews.csv", index_col = 0)

print("\n--Renaming--\n")
# rename() method --> renames a particular row or column in the dataset
reviews = reviews.rename(columns={'reviewer_handle' : 'gamer_handle'})
print("Displaying Modified columns of the dataset : ")
print(reviews.columns)

reviews = reviews.rename(index={0 : 'first_game', 1 : 'second_game'})
print("\nDispalying Modified index names in the dataset : ")
print(reviews)

# rename_axis("axis_title", axis='axis_name') --> names (or) renames a axis
reviews = reviews.rename_axis("games", axis='rows').rename_axis("categories", axis='columns')
print("\nModified rows and columns title in the dataset : ")
print(reviews)

print("\n--Combining--\n")

# concat() method --> combines two dataFrames or Series

pc_reviews = reviews[reviews['platform'] == 'PC']
console_reviews = reviews[reviews['platform'] != 'PC']

print("\nPC reviews data : ")
print(pc_reviews[['game_title', 'platform', 'points']])
print("\nConsole reviews data : ")
print(console_reviews[['game_title', 'platform', 'points']])

combined_reviews = pd.concat([pc_reviews, console_reviews])

print("\nCombined concat data of both pc and console reviews : ")
print(combined_reviews[['game_title', 'platform', 'points']])

# join() method --> combines two different DataFrames and returns the same type of data

left = pc_reviews.set_index(['genre', 'release_year'])
right = console_reviews.set_index(['genre', 'release_year'])

# joins the data that has same genre and release_year
# lsuffix and rsuffix changes the columns names as we have same columns for both the types
joined_reviews = left.join(right, lsuffix='_PC', rsuffix='_CONSOLE')

print("\nCommon data between pc_reviews and console_reviwes (in terms of genre and release year) : ")
print(joined_reviews[['game_title_PC', 'game_title_CONSOLE', 'points_PC', 'points_CONSOLE']])