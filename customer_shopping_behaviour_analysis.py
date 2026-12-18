import pandas as pd

df = pd.read_csv("customer_shopping_behavior.csv")
print(df.head())
print(df.describe(include='all'))
print(df.isnull().sum())
df['Review Rating']=df.groupby('Category')['Review Rating'].transform(lambda x: x.fillna(x.median()))
print(df.isnull().sum())
df.columns = df.columns.str.lower()
df.columns = df.columns.str.replace(' ','_')
print(df.columns)
df=df.rename(columns={'purchase_amount_(usd)':'purchase_amount'})
print(df.columns)

#Create new column
labels=['young adult','Adult','Middle aged','Senior']
df['age group']=pd.qcut(df['age'],q=4,labels=labels)
print(df[['age','age group']])

#purchased fre days
frequency_mapping={
    'Fortnightly':14,
    'Weekly':7,
    'Quaterly':90,
    'Bi-Weekly':14,
    'Annually':365,
    'Every 3 Months':90

}
df['purchase_frequency_days']=df['frequency_of_purchases'].map(frequency_mapping)
df=df.drop('promo_code_used',axis=1)
print(df.columns)


##connecting to sql
# Connecting to MySQL
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

connection_url = URL.create(
    drivername="mysql+pymysql",
    username="root",
    password="karan@2006",
    host="localhost",
    port=3306,
    database="customer_analysis"
)

engine = create_engine(connection_url)

# Test connection
with engine.connect() as connection:
    print("MySQL connected successfully!")

# Upload DataFrame to MySQL
df.to_sql(
    name="customers",
    con=engine,
    if_exists="replace",
    index=False
)

print("Data uploaded successfully!")