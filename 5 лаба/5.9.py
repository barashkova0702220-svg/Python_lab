import pandas as pd
import dask.dataframe as dd
import numpy as np
import time

N = 5_000_000

print("Создание файла может занять время")
np.random.seed(42)
df_raw = pd.DataFrame({
    "id": np.arange(N),
    "category": np.random.choice(["A", "B", "C"], N),
    "value": np.random.rand(N)
})
df_arrow_raw = df_raw.convert_dtypes(dtype_backend="pyarrow")
df_arrow_raw.to_parquet("complex_test.parquet", index=False)

def measure(label, func):
    t0 = time.perf_counter()
    res = func()
    t = time.perf_counter() - t0
    print(f"{label:<30} | Время: {t:.4f} сек.")
    return res

print("\n Вариант 1: Классический pandas")
res1 = measure("Pandas (NumPy)", lambda: pd.read_parquet("complex_test.parquet")
                   .query("value > 0.5")
                   .groupby("category")["value"]
                   .mean())

print("\n Вариант 2: pandas с Arrow ")
res2 = measure("Pandas (Arrow)", lambda: pd.read_parquet("complex_test.parquet", dtype_backend="pyarrow")
                   .query("value > 0.5")
                   .groupby("category")["value"]
                   .mean())

print("\n Вариант 3: Dask-")
ddf_arrow = dd.read_parquet("complex_test.parquet", engine="pyarrow")

res3_lazy = ddf_arrow[ddf_arrow["value"] > 0.5].groupby("category")["value"].mean()

t0 = time.perf_counter()
res3 = res3_lazy.compute()
t_dask = time.perf_counter() - t0
print(f"{'Dask (Arrow)':<30} | Время: {t_dask:.4f} сек.")

# Проверка, что результаты совпадают
print("\nПроверка результатов:")
print("Pandas vs Arrow:", np.allclose(res1.values, res2.values))
print("Pandas vs Dask :", np.allclose(res1.values, res3.values))