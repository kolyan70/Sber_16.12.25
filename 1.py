import pandas as pd

df = pd.read_csv("SBER_250818_251216.csv")  # пока без sep

print("Названия колонок:\n", df.columns.tolist())
print(df.head())