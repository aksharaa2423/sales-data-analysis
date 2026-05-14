#!/usr/bin/env python
# coding: utf-8

# In[1]:


#import pandas as library
get_ipython().system('pip install pandas')


# In[5]:


#load the sales dataset
import pandas as pd
df=pd.read_csv(r"C:\Users\HP Laptop\Downloads\sales_data.csv")
print(df)


# In[6]:


#displaying rows and columns 
print(df.shape)


# In[7]:


#displaying column names
print(df.columns)


# In[8]:


#displaying data types
print(df.dtypes)


# In[9]:


print(df.isnull().sum())


# In[19]:


#create  total sales column
df["Total_Sales"]=df["Quantity"]*df["Price"]
print(df)


# In[20]:


#create total revenue
total_revenue=df["Total_Sales"].sum()
print("Total Revenue:",total_revenue)


# In[22]:


#finding best selling product
best_product=df.groupby("Product")["Quantity"].sum().idxmax()
print("Best Selling Prouct:",best_product)


# In[23]:


#finding average sales
average_sales=df["Total_Sales"].mean()
print("average sales:",average_sales)


# In[24]:


#summary 
print("\n---SALES REPORT---")
print("Total Revenue:",total_revenue)
print("Best selling product:",best_product)
print("Average Sales:",average_sales)


# In[ ]:




