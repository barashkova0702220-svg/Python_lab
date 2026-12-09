import time
import numpy as np
import pandas as pd

print("Обычный pandas")
N = 5_000_000
df = pd.DataFrame({
    "A": np.random.rand(N),
    "B": np.random.randint(1, 100, N)
})

t0 = time.perf_counter()
res_pandas = df[df["A"] > 0.5].groupby("B")["A"].mean()
t_pandas = time.perf_counter() - t0
print(f"Время pandas: {t_pandas:.4f} сек.")


import modin.pandas as mpd
from modin.config import Engine
Engine.put("python")

print("\nModin")
df_modin = mpd.DataFrame({
    "A": np.random.rand(N),
    "B": np.random.randint(1, 100, N)
})

t0 = time.perf_counter()
res_modin = df_modin[df_modin["A"] > 0.5].groupby("B")["A"].mean()
t_modin = time.perf_counter() - t0
print(f"Время Modin: {t_modin:.4f} сек.")

print("\n8.3. Демонстрация out-of-core")
print("В реальной среде Modin автоматически разбивает большие данные на куски.")