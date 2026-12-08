import pandas as pd

df = pd.read_csv("Metro_Interstate_Traffic_Volume_dirty.csv-1.gz")

print(df.head())
print(df.shape)

df = df.dropna(how="all")

text_columns = df.select_dtypes(include="object").columns

for col in text_columns:
    df[col] = df[col].str.strip()

text_columns = ["holiday", "weather_main", "weather_description"]

for col in text_columns:
    df[col] = df[col].str.title()

df = df.drop_duplicates()

df["date_time"] = pd.to_datetime(
    df["date_time"],
    format="%Y-%m-%d %H:%M:%S",
    errors="coerce"
)

df["date"] = df["date_time"].dt.date
df["time"] = df["date_time"].dt.time

print(df.shape)
print(df.dtypes)
print(df.isnull().sum())
print(df.head())

df.to_csv("Metro_Traffic_Cleaned.csv", index=False)