import pandas as pd

''' Dtypes:
The data type for a column in a DataFrame or a Series is known as the dtype.
'''

reviews = pd.read_csv("basics/book_reviews.csv", index_col=0)

print("Dtype of price column in book_reviews dataset : ", reviews.price.dtype)
print("\nDtype of every column in the dataset :\n", reviews.dtypes)
print("\nModified Dtype of points column : ") 
print(reviews.points.astype('float64')) # it doesn't effect the column in dataset
print("\nDtype of index column : ",reviews.index.dtype)

''' Missing Data:
Missing data simply means empty, blank, or unrecorded values in a dataset 
where a piece of information wasn't entered or doesn't exist.
'''

print("\nDisplaying null data in country column : ")
print(reviews[pd.isnull(reviews.country)])

print("\nDisplaying not null data in country column : ")
print(reviews[pd.notnull(reviews.country)])


# fillna(string_text) --> replaces NaN values with text inside fillna
reviews['country'] = reviews.country.fillna("Unknown")
reviews.to_csv("basics/book_reviews.csv")
print("\nModified Country column (NaN --> Unknown) : ")
print(reviews.country)

'''
we could fill each missing value with the first non-null value that 
appears sometime after the given record in the database. 
This is known as the backfill strategy.
'''

print("\npoints column data before backfill strategy : ")
print(reviews['points'])
# replaces the curr NaN with the value of next valid point in this case
reviews['points'] = reviews.points.bfill()
reviews.to_csv("basics/book_reviews.csv")
# store to csv file
print("\nModified points column data after backfill strategy : ")
print(reviews.points)

print("\nReviewer handle (before replace) : ", reviews.reviewer_handle[0])
# replace(old_text, new_text)
reviews['reviewer_handle'] = reviews.reviewer_handle.replace('@tech_arjun', '@tech_arjun_reddy')
print("\nModified Reviewer handle (after replace) : ",reviews.reviewer_handle[0])

# Question : 
# Sometimes the price column is null. How many reviews in the dataset are missing a price?

n_missing_prices = pd.isnull(reviews.price).sum()
print("\nNumber of missing prices :",n_missing_prices)

''' Question:
What are the most common wine-producing regions? 
Create a Series counting the number of times each value 
occurs in the region_1 field. This field is often missing data, 
so replace missing values with Unknown.
'''
# value_counts() --> sorts descending order by default
reviews_per_region = reviews.region_1.fillna("Unknown").value_counts()
# (or)
# reviews_per_region = reviews.region_1.fillna("Unknown").groupby(reviews.region_1.fillna("Unknown")).size().sort_values(ascending=False)
print("\nModified region_1 column frequency : ")
print(reviews_per_region)

