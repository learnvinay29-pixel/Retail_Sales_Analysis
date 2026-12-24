import pandas as pd 

# SERIES:
# sales = pd.Series([1,2,3,4,5])
# print(sales)

# sales = pd.Series([500,1200,300],index=["Jan","Feb","Mar"])
# print(sales)
# print(sales["Jan"]) 
# print(sales.iloc[1])


# DATAFRAMES:
# data = {
#     "Product": ["Chair", "Phone", "Table", "Laptop"],
#     "Category": ["Furniture", "Technology", "Furniture", "Technology"],
#     "Sales": [500, 1200, 900, 2000]
# }
# df = pd.DataFrame(data)
# print(df)
# print(df["Product"])
# print(df[["Product","Sales"]])
# print(df.loc[0,"Product"])
# print(df.iloc[1,2])




sales = {
    "Product":["mo","ch","la","ta"],
    "Category":["tec","fur","tec","fur"],
    "Sales":[500,1000,1500,2000]
}

d = pd.DataFrame(sales)
# print(d)
print(d.loc[0,"Product"])
print(d.iloc[1,2])
