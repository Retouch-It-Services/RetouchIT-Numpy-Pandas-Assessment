import numpy as np
import pandas as pd

# Section 1: NumPy

# 1 Broadcasting & Array Operations
a = np.array([1, 2, 3])
b = np.array([[1], [2], [3]])
print("Q1 Broadcasting & Array Operations:")
print(a + b) 
# Ans: A

# 2 Indexing & Slicing
arr = np.arange(12).reshape(3, 4)
print("\nQ2 Indexing & Slicing:")
print(arr[1:3, 1:3])  
# Ans: A

# 3 Vectorized Operations
arr = np.array([-2, -1, 0, 1, 2])
arr = np.where(arr < 0, 0, arr)
print("\nQ3 Vectorized Operations:")
print(arr)

# 4 Aggregation & NaN Handling
matrix = np.array([[1, np.nan, 3], [4, 5, np.nan]])
row_mean = np.nanmean(matrix, axis=1)
print("\nQ4 Aggregation & NaN Handling:")
print(row_mean)

# 5 Advanced Indexing
data = np.array([10, 20, 30, 40])
idx = np.array([True, False, True, False])
print("\nQ5 Advanced Indexing:")
print(data[idx])  
# Ans: A

# Section 2: Pandas

# 6 DataFrame Creation & Basics
data = {'Name': ['Alice', 'Bob', 'Charlie'], 'Age': [25, 30, 35]}
df = pd.DataFrame(data, index=[100, 101, 102])
print("\nQ6 DataFrame Creation & Basics:")
print(df)

# 7 Handling Missing Data
df2 = pd.DataFrame({'A': [1, 2, np.nan], 'B': [np.nan, 5, 6]})
df2['B'] = df2['B'].fillna(df2['B'].mean())
print("\nQ7 Handling Missing Data:")
print(df2)

# 8 GroupBy & Aggregation
df3 = pd.DataFrame({
    'Region': ['North', 'South', 'North', 'South'],
    'Sales': [100, 200, 150, 250],
    'Profit': [20, 30, 25, 40]})
result = df3.groupby('Region').agg({'Sales': 'sum', 'Profit': 'mean'}).reset_index()
print("\nQ8 GroupBy & Aggregation:")
print(result)

# 9 Merging DataFrames
orders = pd.DataFrame({'order_id': [1, 2], 'cust_id': [101, 102]})
customers = pd.DataFrame({'cust_id': [101, 103], 'name': ['Alice', 'Bob']})
merged = pd.merge(orders, customers, on='cust_id', how='left')
print("\nQ9 Merging DataFrames:")
print(merged)

# 10 Time Series & Resampling
df4 = pd.DataFrame({
    'Date': ['2023-01-05', '2023-01-15', '2023-02-10'],
    'Value': [10, 20, 30]})
df4['Date'] = pd.to_datetime(df4['Date'])
df4 = df4.set_index('Date')
resampled = df4.resample('M').sum()
print("\nQ10 Time Series & Resampling:")
print(resampled)