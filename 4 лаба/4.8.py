import duckdb
import pandas as pd
import numpy as np
import time
import sqlite3
import os

for f in ["big_data.parquet", "compare_test.db"]:
    if os.path.exists(f):
        os.remove(f)

con_duck = duckdb.connect(database=':memory:')

np.random.seed(42)
N = 200_000
df_big = pd.DataFrame({
    "id": np.arange(1, N + 1),
    "category": np.random.choice(["A", "B", "C", "D"], N),
    "value": np.random.rand(N) * 1000
})
parquet_file = "big_data.parquet"
df_big.to_parquet(parquet_file, index=False)
print(f"Файл {parquet_file} создан ({N} строк).")
print("\nЗамер DuckDB (прямой запрос к Parquet-файлу)")
t0 = time.perf_counter()

query_duck = f"""
    SELECT category, SUM(value) as total_value, COUNT(*) as cnt
    FROM read_parquet('{parquet_file}')
    GROUP BY category
    ORDER BY category
"""
df_duck_result = con_duck.execute(query_duck).fetchdf()
t_duck = time.perf_counter() - t0

print("Результат DuckDB:")
print(df_duck_result)
print(f"Время DuckDB: {t_duck:.4f} сек.")

print("\nЗамер SQLite (через pandas)")
t0 = time.perf_counter()

con_sqlite = sqlite3.connect("compare_test.db")
df_big.to_sql("big_data", con_sqlite, if_exists="replace",
              index=False, method="multi", chunksize=500)

query_sqlite = """
    SELECT category, SUM(value) as total_value, COUNT(*) as cnt 
    FROM big_data 
    GROUP BY category
    ORDER BY category
"""
df_sqlite_result = pd.read_sql(query_sqlite, con_sqlite)
t_sqlite = time.perf_counter() - t0

print("Результат SQLite:")
print(df_sqlite_result)
print(f"Время SQLite (включая запись в БД): {t_sqlite:.4f} сек.")

print(f"\n8.4 DuckDB быстрее в {t_sqlite / t_duck:.1f} раз(а).")
con_sqlite.close()