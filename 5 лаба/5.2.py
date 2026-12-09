import pandas as pd
import pyarrow as pa
import numpy as np

s_arr = pd.Series([1, 2, pd.NA, 4, 5], dtype="int64[pyarrow]")
print("2.1. Series int64[pyarrow]:\n", s_arr)
print("Тип:", s_arr.dtype)

s_1 = pd.Series(["A", "B", None], dtype=pd.ArrowDtype(pa.string()))
s_2 = pd.Series(["A", "B", None], dtype="string[pyarrow]")
print("\n2.2. Оба типа идентичны:", s_1.dtype == s_2.dtype)

df_test = pd.DataFrame({"id": [1, 2, 3], "val": [1.1, 2.2, 3.3], "txt": ["A", "B", "C"]})
df_test.to_parquet("test_arrow.parquet", index=False)

df_read = pd.read_parquet("test_arrow.parquet", dtype_backend="pyarrow")
print("\n2.3. Типы при чтении Parquet с dtype_backend='pyarrow':\n", df_read.dtypes)

df_arrow = pd.DataFrame({
    "id": pd.Series([1, 2, 3], dtype="int64[pyarrow]"),
    "txt": pd.Series(["A", "B", "C"], dtype="string[pyarrow]")
})
df_arrow.to_parquet("roundtrip.parquet", index=False)

df_r = pd.read_parquet("roundtrip.parquet", dtype_backend="pyarrow")
print("\n2.4. Типы после round-trip:\n", df_r.dtypes)