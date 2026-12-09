import pyarrow as pa
import pyarrow.compute as pc
import pandas as pd
import numpy as np
import random
import string

np.random.seed(42)
N = 200_000
random.seed(42)

def random_string(length):
    return ''.join(random.choices(string.ascii_letters, k=length))

descriptions = [
    None if random.random() < 0.15 else random_string(random.randint(20, 50))
    for _ in range(N)
]

df_raw = pd.DataFrame({
    "id": np.arange(1, N + 1),
    "category": np.random.choice(["A", "B", "C", "D"], N),
    "description": descriptions,
    "value": np.random.rand(N)
})

df_arrow = df_raw.convert_dtypes(dtype_backend="pyarrow")

table = pa.Table.from_pandas(df_arrow)
print("5.1. Arrow Table успешно создана.")

print("\n5.2. Схема таблицы (table.schema):")
print(table.schema)
print(f"Количество строк: {table.num_rows:,}")

mask = pc.and_(
    pc.greater(table["value"], 0),
    pc.not_equal(table["category"], "D")
)

filtered_table = table.filter(mask)
print(f"\n5.3. Строк после фильтрации: {filtered_table.num_rows:,}")
print(f"(Отфильтровано {table.num_rows - filtered_table.num_rows:,} строк)")

grouped = filtered_table.group_by("category").aggregate([("value", "mean")])

grouped = grouped.rename_columns(["category", "avg_value"])

print("\n5.4. Результат агрегации (PyArrow):")
print(grouped.to_pandas().to_string(index=False))

df_res = grouped.to_pandas(types_mapper=pd.ArrowDtype)

print("\n5.5/5.6. Итоговый DataFrame (pandas + Arrow):")
print(df_res)

print("\nТипы данных (dtypes) в итоговом DataFrame:")
print(df_res.dtypes)