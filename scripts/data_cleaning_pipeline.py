#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd

df = pd.read_csv('../data/superstore.csv')

df.head()


# In[2]:


df.shape


# In[3]:


df.columns


# In[4]:


df.info()


# In[6]:


df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])

print(df[['Order Date', 'Ship Date']].dtypes)


# In[8]:


duplicate_count = df.duplicated().sum()
print(f"Total duplicate rows found: {duplicate_count}")

if duplicate_count > 0:
    df.drop_duplicates(inplace=True)
    print("Duplicate rows successfully removed.")


# In[11]:


df['Shipping Order Lag'] = (df['Ship Date'] - df['Order Date']).dt.days

df[['Order Date', 'Ship Date', 'Shipping Order Lag']].head()


# In[12]:


df.info()


# In[15]:


total_sales = df['Sales'].sum()
total_profit = df['Profit'].sum()

overall_profit_margin = (total_profit / total_sales) * 100

print("--- Global Financial Performance ---")
print(f"Total Sales: ${total_sales:,.2f}")
print(f"Total Profit: ${total_profit:,.2f}")
print(f"Overall Profit Margin: {overall_profit_margin:,.2f}\n")

print("--- REGIONAL PERFORMANCE BREAKDOWN ---")
regional_analysis = df.groupby('Region').agg(
    Total_Sales=('Sales', 'sum'),
    Total_Profit=('Profit', 'sum'),
    Average_Shipping_Delay=('Shipping Order Lag', 'mean') 
).sort_values(by='Total_Sales', ascending=False)

regional_analysis['Profit_Margin_%'] = (regional_analysis['Total_Profit'] / regional_analysis['Total_Sales']) * 100

print(regional_analysis.to_string())


# In[18]:


import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")

df['Year_Month'] = df['Order Date'].dt.to_period('M')

monthly_sales = df.groupby('Year_Month')['Sales'].sum().reset_index()
monthly_sales['Year_Month'] = monthly_sales['Year_Month'].astype(str)


# In[20]:


plt.figure(figsize=(14, 6))
sns.lineplot(data=monthly_sales, x='Year_Month', y='Sales', marker='o', color='#1f77b4', linewidth=2.5)

plt.title('Monthly Sales Performance Trends', fontsize=16, fontweight='bold', pad=15)
plt.xlabel('Timeline (Year-Month)', fontsize=12)
plt.ylabel('Total Sales ($)', fontsize=12)
plt.xticks(rotation=45, ha='right')

plt.tight_layout()
plt.show()


# In[21]:


region_melted = regional_analysis.reset_index().melt(
    id_vars='Region', 
    value_vars=['Total_Sales', 'Total_Profit'], 
    var_name='Metric', 
    value_name='Amount'
)

plt.figure(figsize=(10, 6))
sns.barplot(data=region_melted, x='Region', y='Amount', hue='Metric', palette=['#2b5c8f', '#2ca02c'])

plt.title('Sales vs. Profit Performance by Region', fontsize=16, fontweight='bold', pad=15)
plt.xlabel('Geographic Region', fontsize=12)
plt.ylabel('USD ($)', fontsize=12)
plt.legend(title='Financial Metric')

plt.tight_layout()
plt.show()


# In[22]:


from sqlalchemy import create_engine

DB_USER = "root"
DB_PASS = "GoBuddyRoot2025!"
DB_HOST = "localhost"
DB_NAME = "sales_analytics"

engine = create_engine(f"mysql+pymysql://{DB_USER}:{DB_PASS}@{DB_HOST}/{DB_NAME}")

df_to_upload = df.drop(columns=['Year_Month'], errors='ignore')

print("Migrating dataframe to MySQL...")
df_to_upload.to_sql(name='sales_data', con=engine, if_exists='replace', index=False)
print("Table 'sales_data' successfully created inside MySQL!")


# In[ ]:




