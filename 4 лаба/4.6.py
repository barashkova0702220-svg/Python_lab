import numpy as np
import pandas as pd
import sqlite3
import time
from sqlalchemy import create_engine

np.random.seed(42)
N = 200_000
df_big = pd.DataFrame({
    "id":       np.arange(1, N + 1),
    "value":    np.random.rand(N),
    "category": np.random.choice(["A", "B", "C"], N),
})

engine = create_engine("sqlite:///write_test.db")

t0 = time.perf_counter()
df_big.head(20_000).to_sql("t_default", engine,
                           if_exists="replace", index=False)
t_default = time.perf_counter() - t0
print(f"1) Default (20k строк, по 1): {t_default:.3f} с")

t0 = time.perf_counter()
df_big.to_sql("t_multi", engine, if_exists="replace", index=False,
              method="multi", chunksize=10_000)
t_multi = time.perf_counter() - t0
print(f"2) method='multi', chunksize=10k (200k): {t_multi:.3f} с")

con_raw = sqlite3.connect("write_test.db")
t0 = time.perf_counter()
con_raw.execute("DROP TABLE IF EXISTS t_native")
con_raw.execute("CREATE TABLE t_native (id INTEGER, value REAL, category TEXT)")
con_raw.executemany(
    "INSERT INTO t_native VALUES (?, ?, ?)",
    df_big.itertuples(index=False, name=None),
)
con_raw.commit()
t_native = time.perf_counter() - t0
print(f"3) sqlite3.executemany (200k): {t_native:.3f} с")

t0 = time.perf_counter()
df_big.head(50_000).to_sql("t_test", engine, if_exists="replace",
                           index=False, method="multi", chunksize=10_000)
t_replace = time.perf_counter() - t0

t0 = time.perf_counter()
df_big.head(50_000).to_sql("t_test", engine, if_exists="append",
                           index=False, method="multi", chunksize=10_000)
t_append = time.perf_counter() - t0

print(f"\nif_exists='replace' (50k): {t_replace:.3f} с")
print(f"if_exists='append'  (50k): {t_append:.3f} с")