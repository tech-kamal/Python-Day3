import pandas as pd

# df = pd.read_csv("./Files/FriendsMarks.txt")
# print(df.to_string())

# df = pd.read_csv("./Files/sales.csv")
# newCleanData = df.dropna()
# print(newCleanData.head(10))

'''
saleData = pd.read_csv("./Files/sales_data.csv")
allData = saleData.dropna()
allData.drop_duplicates(inplace=True)
checkDuplicate = allData.duplicated()
nd = allData.to_csv("./Files/UniqueData.csv", index=False)
print(nd)
'''


# '''
df = pd.read_csv("./Files/UniqueData.csv")
product_sales = df.groupby("Product")
print(product_sales.count())
product_sales = df.groupby("Product")["Price"]
# print(product_sales.count())
product_sales = df.groupby("Product")["Price"].sum().reset_index()
print(product_sales)

# '''


