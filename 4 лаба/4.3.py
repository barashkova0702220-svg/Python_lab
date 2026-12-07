import numpy as np
import pandas as pd
from sqlalchemy import create_engine, text

np.random.seed(42)
n = 1000
engine = create_engine("sqlite:///lab.db")

df_emp = pd.DataFrame({
    "id":         np.arange(1, n + 1),
    "name":       [f"Employee_{i}" for i in range(1, n + 1)],
    "department": np.random.choice(
        ["IT", "HR", "Sales", "Marketing", "Finance"], size=n),
    "salary":     np.round(np.random.uniform(40_000, 250_000, size=n), 2),
    "hire_date":  pd.to_datetime("2015-01-01")
                  + pd.to_timedelta(np.random.randint(0, 3650, size=n),
                                    unit="D"),
})

df_emp.to_sql("employees", engine, if_exists="replace", index=False)
print("Таблица employees создана")
df_table = pd.read_sql_table("employees", engine)
df_query = pd.read_sql_query("SELECT * FROM employees", engine)

print("\nread_sql_table первые 3 строки:\n", df_table.head(3))
print("\nread_sql_query первые 3 строки:\n", df_query.head(3))