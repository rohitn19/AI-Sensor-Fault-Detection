import pandas as pd

df = pd.read_csv("data/sensor_data.csv")

# Check count
print(df['Fault'].value_counts())

# Check percentage
print(df['Fault'].value_counts(normalize=True) * 100)