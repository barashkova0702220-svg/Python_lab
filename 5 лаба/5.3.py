import pyarrow as pa
import pandas as pd
import datetime

data = {
    "id": pa.array([1, 2, 3], type=pa.int64()),
    "name": pa.array(["Alice", "Bob", "Charlie"], type=pa.string()),
    "created_at": pa.array([datetime.datetime(2023, 1, 1),
                            datetime.datetime(2023, 1, 2),
                            datetime.datetime(2023, 1, 3)], type=pa.timestamp('ms')),
    "is_active": pa.array([True, False, True], type=pa.bool_())
}
table = pa.Table.from_pydict(data)

df_standard = table.to_pandas()
print("3.2:\n", df_standard.dtypes)

df_arrow = table.to_pandas(types_mapper=pd.ArrowDtype)
print("\n3.3:\n", df_arrow.dtypes)

print("\n3.4.Данные из внешнего источника сохранены в Arrow-формате.")