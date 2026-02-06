import os
from dotenv import load_dotenv
import psycopg2

load_dotenv(override=True)

url = os.getenv("DATABASE_URL")
print("DATABASE_URL =", url)

# psycopg2 wants postgresql:// (no "+psycopg2")
pg_url = url.replace("postgresql+psycopg2://", "postgresql://", 1)
print("PG_URL       =", pg_url)

conn = psycopg2.connect(pg_url)
cur = conn.cursor()
cur.execute("select 1;")
print("select 1 ->", cur.fetchone())
cur.close()
conn.close()
print("OK")
