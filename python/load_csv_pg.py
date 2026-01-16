import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

# ======================
# 1. LOAD CSV
# ======================
csv_path = "amazon_sales.csv"
df = pd.read_csv(csv_path, low_memory=False)

# Remove pandas index if any
df = df.reset_index(drop=True)
if "index" in df.columns:
    df = df.drop(columns=["index"])

print("CSV loaded")
print("Rows:", len(df))
print("Columns:", len(df.columns))

# ======================
# 2. POSTGRES CONNECTION
# ======================
url = URL.create(
    drivername="postgresql+psycopg2",
    username="postgres",
    password="Postgres@123",
    host="localhost",
    port=5432,
    database="ecommerce_analysis"
)

engine = create_engine(url)

print("PostgreSQL connected")

# ======================
# 3. CREATE + INSERT TABLE
# ======================
df.to_sql(
    name="amazon_sales",
    con=engine,
    if_exists="replace",   # 🔥 IMPORTANT
    index=False,
    chunksize=5000,
    method="multi"
)

print("DATA SUCCESSFULLY IMPORTED")
