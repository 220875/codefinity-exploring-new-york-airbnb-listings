import pandas as pd

df = pd.read_csv("airbnb.csv")

df = df.dropna()