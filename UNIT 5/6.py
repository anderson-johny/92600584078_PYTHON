import pandas as pd

df1 = pd.read_csv("students.csv")

print("DataFrame from CSV File:")
print(df1)
df2 = pd.read_excel("students.xlsx")

print("\nDataFrame from Excel File:")
print(df2)

print("\nFirst Five Rows:")
print(df1.head())

print("\nDataFrame Information:")
df1.info()
