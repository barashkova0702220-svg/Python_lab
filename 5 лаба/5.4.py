import pandas as pd
import numpy as np
import random
import string

np.random.seed(42)
N = 200_000

def random_string(length):
    return ''.join(random.choices(string.ascii_letters, k=length))

descriptions = [
    None if random.random() < 0.15 else random_string(random.randint(20, 50))
    for _ in range(N)
]

df = pd.DataFrame({
    "id": np.arange(1, N + 1),
    "category": np.random.choice(["A", "B", "C", "D"], N),
    "description": descriptions,
    "value": np.random.rand(N)
})

df.to_csv("lab_data.csv", index=False)
print("4.2. Файл сохранен.")

df_standard = pd.read_csv("lab_data.csv")
mem_std = df_standard.memory_usage(deep=True).sum() / (1024**2)

df_arrow = pd.read_csv("lab_data.csv", dtype_backend="pyarrow")
mem_arrow = df_arrow.memory_usage(deep=True).sum() / (1024**2)

print("Типы:\n", df_standard.dtypes)
print(f"Память: {mem_std:.2f} МБ")

print("Типы:\n", df_arrow.dtypes)
print(f"Память: {mem_arrow:.2f} МБ")

print(f"\nЭкономия памяти: {mem_std / mem_arrow:.1f} раз(а)")