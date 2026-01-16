import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("amazon_sales_final.csv", encoding="utf-8")

print(df.head())
print(df.info())
print(df.describe())

# ORDER STATUS DISTRIBUTION - 
# The majority of orders are in Shipped / Delivered status, indicating strong fulfillment performance. 
# However, a noticeable portion of orders are Cancelled, 
# which may require further analysis to understand cancellation reasons and reduce revenue loss
df['Status'].value_counts().plot(kind='bar')
plt.title("Order Status Distribution")
plt.show()
df.groupby('Category')['Amount'].sum().sort_values(ascending=False).plot(kind='bar')
plt.title("Total Sales by Category")
plt.show() 

# ORDERS BY FULFILLMENT TYPE -
# Majority of orders are fulfilled through the Merchant fulfillment model.
# This indicates higher operational control but also increased responsibility
# for shipping and delivery performance.
# Optimizing merchant logistics can significantly improve delivery efficiency
# and customer satisfaction.
df['Fulfilment'].value_counts().plot(kind='bar')
plt.title('Orders by Fulfilment Type')
plt.xlabel('Fulfilment')
plt.ylabel('Number of Orders')
plt.show()

# SALES AMOUNT DISTRIBUTION - 
# Sales amounts are skewed towards lower-value orders,
# with a small number of high-value orders contributing
# significantly to total revenue.
# Introducing upselling or bundle offers could increase
# average order value and overall sales.
df['Amount'].dropna().plot(kind='hist', bins=30)
plt.title('Sales Amount Distribution')
plt.xlabel('Amount')
plt.ylabel('Frequency')
plt.show()

# TOP 10 STATES BY ORDERS - 
# A significant portion of orders comes from the top 10 states,
# indicating strong regional demand concentration.
# These states represent key revenue markets for the business.
# Targeted marketing and faster delivery in these regions
# can further boost sales and customer retention.
df['ship-state'].value_counts().head(10).plot(kind='bar')
plt.title('Top 10 States by Number of Orders')
plt.xlabel('State')
plt.ylabel('Orders')
plt.show()

#CATEGORY WISE ORDERS -
# A few product categories contribute the majority of sales.
# This indicates strong customer preference for specific categories.
# Low-performing categories may require promotional strategies or can be reviewed for discontinuation.
df['Category'].value_counts().plot(kind='bar')
plt.title('Orders by Product Category')
plt.xlabel('Category')
plt.ylabel('Orders')
plt.show()