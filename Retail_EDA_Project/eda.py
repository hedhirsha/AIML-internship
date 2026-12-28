import pandas as pd
import numpy as np 
import matplotlib.pyplot as plt
import seaborn as sns 

df = pd.read_csv("synthetic_dataset.csv")
print("stock values: ")
print(df["Stock"].unique()[:20])

print("Stock Datatype: ")
print(df["Stock"].dtype)

print(df.head())

print(df.info())

print(df.shape)

print("Missing values in each column")
print(df.isnull().sum())

missing_percentage =(df.isnull().sum()/len(df))*100

print("missing value percentage")
print(missing_percentage)

duplicate_count =df.duplicated().sum()

print("number of duplicate rows ",duplicate_count)

df= df.drop_duplicates()
print("Shape after removing duplicates : ",df.shape)

df["Category"] = df["Category"].fillna("Unknown")

columns =["Price","Rating","Discount"]

for col in columns:
    df[col]= pd.to_numeric(df[col],errors ="coerce")
    df[col]=df[col].fillna(df[col].median())

df["Stock"]= df["Stock"].fillna(df["Stock"].mode()[0])



print("Missing values after preprocessing")
print(df.isnull().sum())

columns =["Price","Rating","Discount"]

for col in columns:
    Q1=df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)

    IQR = Q3-Q1

    
    lower_limit = Q1-1.5*IQR
    upper_limit = Q1+1.5*IQR

    outliers =df[(df[col]<lower_limit)|(df[col]>upper_limit)]
    print("Outliers in ",col,":",len(outliers))

for col in columns:
    plt.figure(figsize =(8,4))
    sns.boxplot(x=df[col])
    plt.title("Box plot of "+col)
    plt.xlabel(col)
    plt.savefig("graphs/columns.png")
    plt.show()


plt.figure(figsize =(8,5))
sns.countplot(data = df,x="Category")
plt.title("Product Category Distribution")
plt.xlabel("Category")
plt.ylabel("Count")
plt.xticks(rotation= 45)

plt.savefig("graphs/Category.png")

plt.show()

plt.figure(figsize =(8,5))
sns.histplot(df["Price"],bins =20,kde =True)
plt.title("Price Distribution")
plt.xlabel("frequency")

plt.savefig("graphs/price.png")
plt.show()

plt.figure(figsize =(8,5))

sns.scatterplot(data = df,x="Price",y="Rating", hue ="Category" ,palette ="Set1")
plt.title("price vs rating by Category")
plt.xlabel("Price")
plt.ylabel("Rating")


plt.legend(title ="Category")
plt.savefig("graphs/price_vs_rating.png")
plt.show()

df.to_csv("cleaned_retail_dataset.csv",index=False)
print("cleaned dataset saved successfully")


