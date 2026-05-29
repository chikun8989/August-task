import pandas as pd 

df = pd.DataFrame({
    "name":["A","B",None],
    "age": [20,None,25]
})

df["age"] = df['age'].fillna(0)
print(df)

print("drop",df.dropna())

df.fillna(method="ffill",inplace = True)
print(df)