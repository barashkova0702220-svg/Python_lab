# =============================================================
# ЗАДАЧА 6. Партиционирование и Pushdown-фильтрация.
# (Полностью исправленный скрипт)
# =============================================================
import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
import pyarrow.dataset as ds
import numpy as np
import shutil
import os

if os.path.exists("sales_parquet"):
    shutil.rmtree("sales_parquet")

np.random.seed(42)
N = 300_000
start_date = pd.to_datetime("2023-01-01")
end_date = pd.to_datetime("2024-12-31")

random_dates_ns = np.random.randint(
    low=start_date.value,
    high=end_date.value,
    size=N,
    dtype=np.int64
)

df = pd.DataFrame({
    "order_id": np.arange(1, N + 1),
    "region": np.random.choice(["North", "South", "West", "East"], N),
    "order_date": pd.to_datetime(random_dates_ns),
    "amount": np.random.uniform(10.0, 1000.0, N),
    "customer": [f"cust_{np.random.randint(1, 50000)}" for _ in range(N)]
})
df["year"] = df["order_date"].dt.year
print("6.1-6.2. DataFrame создан, столбец year добавлен.")

table = pa.Table.from_pandas(df)
pq.write_to_dataset(
    table,
    root_path="sales_parquet",
    partition_cols=["region", "year"]
)
print("6.3. Данные сохранены в Parquet-датасет с партиционированием.")
filter_cond = [("region", "==", "North"), ("amount", ">", 500)]

print("\n[Способ 1] pd.read_parquet с filters")
df_pd = pd.read_parquet("sales_parquet", filters=filter_cond)
print(f"Прочитано строк (Pandas): {len(df_pd)}")

print("\n[Способ 2] pyarrow.dataset")
dataset = ds.dataset("sales_parquet", format="parquet", partitioning="hive")
filter_expr = (ds.field("region") == "North") & (ds.field("amount") > 500)
fragments_all = list(dataset.get_fragments())
print(f"Фрагментов в датасете ДО фильтра: {len(fragments_all)}")

filtered_fragments = list(dataset.get_fragments(filter=filter_expr))
print(f"Фрагментов ПОСЛЕ применения фильтра: {len(filtered_fragments)}")

filtered_table = dataset.to_table(filter=filter_expr)
df_arrow = filtered_table.to_pandas(types_mapper=pd.ArrowDtype)
print(f"Прочитано строк (Arrow): {len(df_arrow)}")

print("\n6.6. Результаты совпадают:", len(df_pd) == len(df_arrow))