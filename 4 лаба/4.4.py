import time
import tracemalloc
import pandas as pd
from sqlalchemy import create_engine, text

engine = create_engine("sqlite:///lab.db")
MIN_SALARY = 200_000
sql = text("""
    SELECT * FROM employees
    WHERE salary > :min_salary AND department = :dept
""")
df_param = pd.read_sql(
    sql.bindparams(min_salary=MIN_SALARY, dept="IT"), engine
)
print(f"[SQL-фильтр] найдено строк: {len(df_param)}")

tracemalloc.start()
t0 = time.perf_counter()
df_all = pd.read_sql("SELECT * FROM employees", engine)
df_pandas_filter = df_all[
    (df_all["salary"] > MIN_SALARY) &
    (df_all["department"] == "IT")
]
t_pandas = time.perf_counter() - t0
mem_pandas = tracemalloc.get_traced_memory()[1]
tracemalloc.stop()

tracemalloc.start()
t0 = time.perf_counter()
df_sql_filter = pd.read_sql(
    sql.bindparams(min_salary=MIN_SALARY, dept="IT"), engine
)
t_sql = time.perf_counter() - t0
mem_sql = tracemalloc.get_traced_memory()[1]
tracemalloc.stop()

print(f"\n{'Подход':<25}{'Время, с':<12}{'Пик памяти, МБ':<15}{'Строк'}")
print(f"{'pandas-фильтр':<25}{t_pandas:<12.4f}"
      f"{mem_pandas / 1024**2:<15.2f}{len(df_pandas_filter)}")
print(f"{'SQL-фильтр':<25}{t_sql:<12.4f}"
      f"{mem_sql / 1024**2:<15.2f}{len(df_sql_filter)}")
print("\nРезультаты совпадают:", df_pandas_filter.shape == df_sql_filter.shape)