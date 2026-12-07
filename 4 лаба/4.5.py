import numpy as np
import pandas as pd
import time
import tracemalloc
from sqlalchemy import create_engine

engine = create_engine("sqlite:///lab.db")
N = 200
np.random.seed(42)

print(f"Генерация {N:,} строк...")
df_events = pd.DataFrame({
    "event_id": np.arange(1, N + 1, dtype="int64"),
    "user_id": np.random.randint(1, 10_000, size=N, dtype="int32"),
    "amount": np.round(np.random.uniform(1, 1000, size=N), 2),
})

df_events.to_sql("events", engine, if_exists="replace", index=False,
                 chunksize=100_000, method="multi")
print("Таблица events успешно создана в базе данных.")

tracemalloc.start()
t0 = time.perf_counter()

df_full = pd.read_sql("SELECT * FROM events", engine)

t_full = time.perf_counter() - t0
mem_full = tracemalloc.get_traced_memory()[1] / 1024 ** 2
tracemalloc.stop()

print(f"\n5.2")
print(f"Время: {t_full:.2f} с | Пик памяти: {mem_full:.1f} МБ")

del df_full

total_sum = 0.0
total_count = 0

print(f"\n5.3")
for i, chunk in enumerate(pd.read_sql_query("SELECT amount FROM events",
                                            engine, chunksize=100_000)):
    total_sum += chunk["amount"].sum()
    total_count += len(chunk)

    if i < 3:
        print(f"  - Обработан чанк {i + 1}: {len(chunk):,} строк")

t_chunk = time.perf_counter() - t0
print(f"Время: {t_chunk:.2f} с")
print(f"Результат агрегации (Python): Сумма = {total_sum:.2f}, Строк = {total_count}")

t0 = time.perf_counter()
df_sql_agg = pd.read_sql("SELECT SUM(amount) AS total_sum, COUNT(*) AS total_count FROM events", engine)
t_sql = time.perf_counter() - t0

print(f"\n5.4")
print(f"Время: {t_sql:.2f} с")
print(f"Результат агрегации (SQL): Сумма = {df_sql_agg['total_sum'][0]:.2f}, Строк = {df_sql_agg['total_count'][0]}")