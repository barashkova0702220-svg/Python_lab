import dask.dataframe as dd
import pandas as pd
import numpy as np
import time

np.random.seed(42)
N = 5_000_000
print(f"Генерация {N} строк...")
df_big = pd.DataFrame({
    "id": np.arange(N),
    "group": np.random.choice(["X", "Y", "Z"], N),
    "value": np.random.rand(N)
})
df_big.to_parquet("big_dask_test.parquet", index=False)

ddf = dd.read_parquet("big_dask_test.parquet")
print(f"\n7.2. Dask DataFrame создан. Количество партиций: {ddf.npartitions}")

print("\n7.3. Построение ленивого графа")
lazy_result = ddf[ddf["value"] > 0.5].groupby("group")["value"].mean()

print("Запуск вычислений (compute)...")
t0 = time.perf_counter()
result_dask = lazy_result.compute()
t_dask = time.perf_counter() - t0
print(f"Результат Dask:\n{result_dask}")
print(f"Время Dask: {t_dask:.4f} сек.")

print("\n7.4. Замер в классическом pandas")
t0 = time.perf_counter()
df_pandas = pd.read_parquet("big_dask_test.parquet")
result_pandas = df_pandas[df_pandas["value"] > 0.5].groupby("group")["value"].mean()
t_pandas = time.perf_counter() - t0
print(f"Результат pandas:\n{result_pandas}")
print(f"Время pandas: {t_pandas:.4f} сек.")
print(f"\nDask быстрее в {t_pandas / t_dask:.1f} раз (за счет распараллеливания по ядрам).")