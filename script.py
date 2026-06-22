import pandas as pd

df = pd.read_excel('shanghai_telecom.xlsx', usecols='C:G')
df = df.dropna()
df['start time'] = pd.to_datetime(df['start time']).dt.time
df['end time'] = pd.to_datetime(df['end time']).dt.time
print(df)

df.to_excel('shanghai_telecom_filtered.xlsx', index=False)