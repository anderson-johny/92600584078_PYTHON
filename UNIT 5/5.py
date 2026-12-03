import pandas as pd
data = {
    'Name': ['Rahul', 'Priya', 'Amit', 'Neha', 'Karan'],
    'Age': [20, 21, 19, 22, 20],
    'Marks': [85, 90, 75, 95, 80]
}

df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)

print("\nFirst 5 Rows:")
print(df.head())

print("\nLast 5 Rows:")
print(df.tail())

print("\nDataFrame Information:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe())

print("\nAverage Marks:")
print(df['Marks'].mean())

print("\nMaximum Marks:")
print(df['Marks'].max())

print("\nMinimum Marks:")
print(df['Marks'].min())

print("\nData Sorted by Marks:")
print(df.sort_values(by='Marks'))

print("\nStudents Scoring More Than 80:")
print(df[df['Marks'] > 80])