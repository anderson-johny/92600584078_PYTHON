import pandas as pd

data = {
    'Name': ['AJ', 'Akashay', 'John', 'Naf', 'Karanan'],
    'Age': [20, None, 19, 22, None],
    'Marks': [85, 90, None, 95, 80]
}

df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)

print("\nDataFrame after dropna():")
print(df.dropna())

print("\nDataFrame after fillna(0):")
print(df.fillna(0))

df['Age'] = df['Age'].fillna(df['Age'].mean())

print("\nDataFrame after filling missing Age:")
print(df)
