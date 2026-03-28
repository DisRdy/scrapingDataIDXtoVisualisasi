import requests
import pandas as pd
from sqlalchemy import create_engine, text

DB_USER = "de_user"
DB_PASS = "de_pass123"
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "latihan_db"

ENGINE = create_engine(f"postgresql+psycopg2://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}")

# Extract
def extract_users():
    url = "https://jsonplaceholder.typicode.com/users"
    response = requests.get(url)
    data = response.json()
    return pd.DataFrame(data)

# TRANSFORM
def transform_users(df):
    users = pd.DataFrame({
        "id": df["id"],
        "name": df["name"],
        "email": df["email"],
        "city": df["address"].apply(lambda x: x["city"]),
        "company_id":df["company"].apply(lambda x: x["name"]),
    })
    companies = pd.DataFrame({
	    "company_id":df["company"].apply(lambda x: x["name"])
	}).drop_duplicates()

    return users, companies

# LOAD
def load_data(users, companies):
    with ENGINE.connect() as conn:

        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS companies (
                company_id TEXT PRIMARY KEY
            );
        """))

        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS users (
                id INT PRIMARY KEY,
                name TEXT,
                email TEXT,
                city TEXT,
                company_id TEXT,
                FOREIGN KEY (company_id) REFERENCES companies(company_id)
            );
        """))

        conn.commit()

        for _, row in companies.iterrows():
            conn.execute(text("""
                INSERT INTO companies (company_id)
                VALUES (:company_id)
                ON CONFLICT (company_id) DO NOTHING
            """), row.to_dict())

        for _, row in users.iterrows():
            conn.execute(text("""
                INSERT INTO users (id, name, email, city, company_id)
                VALUES (:id, :name, :email, :city, :company_id)
                ON CONFLICT (id) DO NOTHING
            """), row.to_dict())

        conn.commit()
# MAIN
def run():
    print("Extract...")
    df = extract_users()

    print("Transform...")
    users, companies  = transform_users(df)

    print("Load...")
    load_data(users, companies)

    print("Selesai!")

if __name__ == "__main__":
    run()

# TEstt VM CONNECT