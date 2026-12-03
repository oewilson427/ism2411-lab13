# Self-Assessment
# 1. A Boolean filter checks each row and keeps only the rows that meet the condition.
#
# 2. df["revenue"] returns a Series, while df[["revenue"]] returns a DataFrame.
#    This matters because some pandas operations require a DataFrame instead of a Series.
#
# 3. pandas makes data analysis easier to repeat because the steps are saved in code.
#    It is also easier to use when working with larger amounts of data.

# Exercise 1: Load and inspect the data
import pandas as pd

df = pd.read_csv('data/retail_sales.csv')

print("First five rows:")
print(df.head())

print("Dataset shape:")
print(df.shape)

print("Column names:")
print(df.columns.tolist())

print("Data types:")
print(df.dtypes)

# Exercise 2: Filter by region
south = df[df['region'] == 'South']

print("Number of South orders:")
print(len(south))

print("First five South orders:")
print(south.head())

# Exercise 3: Find the top five orders by revenue
top_five = df.sort_values('revenue', ascending=False).head(5)

print("Top five orders by revenue:")
print(top_five)

# Exercise 4: Filter South orders over $1,000
big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]

print("South orders over $1,000:")
print(len(big_south))
print(big_south.head())

# Exercise 5: Calculate revenue per unit
df['per_unit'] = df['revenue'] / df['quantity']

print("Revenue per unit:")
print(df.head())

print("Average revenue per unit:")
print(df['per_unit'].mean())

# Exercise 6: Explore regions
print("Unique regions:")
print(df['region'].unique())

print("Number of orders in each region:")
print(df['region'].value_counts())

# Exercise 7: Select specific columns
selected_columns = df[['region', 'product', 'revenue']]

print("Selected columns:")
print(selected_columns.head())

print("Selected DataFrame shape:")
print(selected_columns.shape)

# Exercise 8: Save the explored data
df.to_csv('data/explored.csv', index=False)

print("Explored data saved successfully!")