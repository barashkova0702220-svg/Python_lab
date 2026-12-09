import numpy as np
import pandas as pd
import time

np.random.seed(42)
N = 1_000_000

df_numpy = pd.DataFrame({
    "col1": [f"String_data_one_{i}" for i in range(N)],
    "col2": [f"String_data_two_{i}" for i in range(N)],
    "col3": [f"String_data_three_{i}" for i in range(N)],
})

mem_numpy = df_numpy.memory_usage(deep=True).sum() / (1024**2)
print(f"1.2. Память с NumPy object dtype: {mem_numpy:.2f} МБ")
print("Типы данных (NumPy):\n", df_numpy.dtypes)

df_arrow = df_numpy.astype("string[pyarrow]")

mem_arrow = df_arrow.memory_usage(deep=True).sum() / (1024**2)
print(f"\n1.3. Память с Arrow dtype: {mem_arrow:.2f} МБ")
print("Типы данных (Arrow):\n", df_arrow.dtypes)
print(f"Экономия памяти: {mem_numpy / mem_arrow:.1f} раз(а)")

df_numpy['val'] = np.random.randint(1, 100, N)
df_arrow['val'] = df_numpy['val']


t0 = time.perf_counter()
с = df_numpy.groupby("col1")["val"].sum()
t_numpy = time.perf_counter() - t0

t0 = time.perf_counter()
с = df_arrow.groupby("col1")["val"].sum()
t_arrow = time.perf_counter() - t0

print(f"\n1.4. Скорость groupby:")
print(f"NumPy: {t_numpy:.4f} сек.")
print(f"Arrow: {t_arrow:.4f} сек.")