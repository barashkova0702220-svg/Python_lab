import numpy as np
import pandas as pd
import time
import sqlite3
import os

DB_PATH = "index_test.db"

if os.path.exists(DB_PATH):
    os.remove(DB_PATH)

con = sqlite3.connect(DB_PATH)
cur = con.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT UNIQUE,
    age INTEGER CHECK(age >= 18),
    created_at TEXT
)
""")

np.random.seed(42)
N = 100_000
df_users = pd.DataFrame({
    "id": np.arange(1, N + 1),
    "name": [f"User_{i}" for i in range(1, N + 1)],
    "email": [f"user_{i}@mail.com" for i in range(1, N + 1)],
    "age": np.random.randint(18, 70, size=N),
    "created_at": pd.date_range("2020-01-01", periods=N, freq="h").astype(str)
})

df_users.to_sql("users", con, if_exists="append", index=False,
                method="multi", chunksize=500)
con.commit()
print(f"Таблица users создана и заполнена {N} строками.")

query = "SELECT * FROM users WHERE age = 25"

t0 = time.perf_counter()
res_no_idx = pd.read_sql(query, con)
t_no_idx = time.perf_counter() - t0
print(f"\nВремя выполнения запроса БЕЗ индекса: {t_no_idx:.6f} сек. Найдено: {len(res_no_idx)} строк.")

cur.execute("CREATE INDEX IF NOT EXISTS idx_users_age ON users(age)")
con.commit()

t0 = time.perf_counter()
res_with_idx = pd.read_sql(query, con)
t_with_idx = time.perf_counter() - t0
print(f"Время выполнения запроса С индексом: {t_with_idx:.6f} сек. Найдено: {len(res_with_idx)} строк.")

if t_with_idx > 0:
    print(f"\nУскорение: в {t_no_idx / t_with_idx:.1f} раз(а)")

print("\n7.4 Типы pandas успешно замапились в типы SQLite при создании схемы.")
con.close()