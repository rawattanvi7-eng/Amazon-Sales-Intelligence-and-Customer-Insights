# Amazon Sales Intelligence & Customer Insights

## 📌 Project Overview
This project focuses on performing an **end-to-end analysis of Amazon e-commerce sales data** to uncover meaningful business insights related to **order trends, fulfillment performance, sales distribution, and regional demand**.

The analysis is conducted using **SQL for structured querying** and **Python for exploratory data analysis (EDA) and visualization**, simulating a real-world **Business Data Analyst workflow**.

---

## 🎯 Business Objectives
The primary goals of this project are:
- Understand overall order and sales performance
- Analyze order status and fulfillment methods
- Identify high-performing states and regions
- Study sales amount distribution patterns
- Derive actionable insights to support data-driven business decisions

---

## 🗂️ Dataset Information
- **Source:** Amazon E-Commerce Sales Dataset (Kaggle)
- **Data Type:** CSV files
- **Key Features:**
  - Order ID
  - Order Status
  - Fulfillment Type
  - Sales Amount
  - State / Region
  - Order Date

*Note: The dataset was cleaned and preprocessed to handle encoding issues, missing values, and inconsistent data types.*

---

## 🛠️ Tools & Technologies Used
- **Python** (Pandas, Matplotlib)
- **SQL** (Joins, Group By, Subqueries)
- **Jupyter Notebook**
- **PostgreSQL**
- **VS Code**
- **Git & GitHub**

---

## 📊 Exploratory Data Analysis (EDA)
The following analyses were performed using Python:

### 1️⃣ Order Status Distribution
- Visualized the proportion of delivered, cancelled, returned, and pending orders.
- Helped assess operational efficiency and order completion rate.

### 2️⃣ Orders by Fulfillment Type
- Compared Amazon-fulfilled vs Merchant-fulfilled orders.
- Provided insights into dependency on Amazon logistics.

### 3️⃣ Sales Amount Distribution
- Analyzed the spread of order values.
- Identified skewness and presence of high-value orders.

### 4️⃣ Top 10 States by Number of Orders
- Ranked states based on order volume.
- Highlighted key regional markets for sales concentration.

---

## 📈 Key Business Insights
- A majority of orders are successfully delivered, indicating strong fulfillment efficiency.
- Amazon fulfillment dominates over merchant fulfillment, reflecting customer trust in Amazon logistics.
- Sales amount distribution is right-skewed, with most orders falling in the lower price range.
- A small number of states contribute to a large proportion of total orders, indicating region-wise demand concentration.

---

## 🧮 SQL Analysis
SQL queries were used to answer critical business questions such as:
- Total sales and order count by state
- Fulfillment-wise order performance
- Status-wise sales contribution
- Identification of high-revenue regions

Advanced SQL concepts including **JOINs, GROUP BY, HAVING clauses, and subqueries** were applied.

---

## 📂 Project Structure
Amazon Sales Intelligence and Customer Insights/
│
├── README.md
│
├── data/
│   ├── raw data/
│   │   └── amazon_sales.csv
│   │
│   └── processed data/
│       └── amazon_sales_final.csv
│
├── python/
│   ├── load_csv_pg.py
│   └── ecommerce_eda.py
│
└── sql/
    └── ecommerce_analysis.sql

---

## 🏁 Conclusion
This project demonstrates the ability to:
- Perform structured data analysis using SQL
- Conduct in-depth exploratory analysis using Python
- Translate raw data into meaningful business insights
- Communicate findings clearly through visualizations

The insights derived can help businesses optimize fulfillment strategies, target high-performing regions, and improve overall sales performance.

---

## 📌 Resume Highlight
**Amazon Sales Intelligence & Customer Insights**  
Performed end-to-end e-commerce sales and customer analysis using SQL and Python to derive actionable business insights.

---

## 🚀 Future Enhancements
- Add time-series sales trend analysis
- Build an interactive dashboard using Power BI or Tableau
- Apply customer segmentation techniques
- Automate data pipeline for real-time analysis

---

## 🤝 Let's Connect
If you have any feedback or suggestions, feel free to connect or raise an issue!