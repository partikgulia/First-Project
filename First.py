import pandas as pd
import matplotlib.pyplot as plt

#load dataset

df = pd.read_csv('sales.csv')
print("\nOriginal data:")
print(df)
print("\nMissing Value")
print(df.isnull().sum())

# Remove dulpicate rows
df =df.drop_duplicates()


# clean text columms
df['product'] =df['product'].str.strip()
df['category'] =df['category'].str.strip()
df['region']= df['region'].str.strip().str.title()

#convert date to daytime
#invalid date become Nat (missing date)
df['date']=pd.to_datetime(df['date'],errors='coerce')

#Drop the rows with missing important values

df =df.dropna(subset=['date',"product","quantity","price"])

#remove invalid data
df= df[(df['quantity'] > 0 )& (df['price']> 0)]

#removing outliers
df =df[df["price"]<100000]

#calculating revenue
df["revenue"]=df["quantity"]* df["price"]

#Showing clean data
print("\nCleaned data")
print(df)

#Analysis of data 
print("\nTotal revenue:",df["revenue"].sum())
sales_by_product = df.groupby("product")["revenue"].sum().sort_values(ascending=False)
print("\nRevenue by product:")
print(sales_by_product)

sales_by_region = df.groupby("region")["revenue"].sum().sort_values(ascending=False)
print("\nRevenue by region:")
print(sales_by_region)

#Save the clean data
df.to_csv("cleaned_sales.csv", index =False)

#Create the chart 
sales_by_product.plot(kind='bar',color='skyblue')

plt.title("Revenue by product")
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("revenue_by_product.png")
plt.show()