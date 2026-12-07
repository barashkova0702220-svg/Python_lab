import pandas as pd
import numpy as np
import sqlite3
from datetime import datetime

source_db = "source_employees.db"
con_src = sqlite3.connect(source_db)
np.random.seed(42)
df_source = pd.DataFrame({
    "id": np.arange(1, 101),
    "name": [f"Emp_{i}" for i in range(1, 101)],
    "department": np.random.choice(["IT", "HR", "Sales"], 100),
    "salary": np.random.randint(50000, 150000, 100),
    "hire_date": pd.to_datetime("2015-01-01") + pd.to_timedelta(np.random.randint(0, 3000, 100), unit="D")
})
df_source.to_sql("employees", con_src, if_exists="replace", index=False)
con_src.close()
print("Источник данных (source_employees.db) готов.")

print("\n9.1")
con_src = sqlite3.connect(source_db)

query_extract = """
    SELECT id, name, department, salary, hire_date 
    FROM employees 
    WHERE salary > 60000
"""
df_extracted = pd.read_sql(query_extract, con_src)
con_src.close()
print(f"Извлечено строк: {len(df_extracted)}")

print("\n9.2")
df_transformed = df_extracted.copy()

df_transformed['salary_category'] = pd.cut(
    df_transformed['salary'],
    bins=[0, 80000, 120000, float('inf')],
    labels=['Low', 'Medium', 'High']
)

df_transformed['hire_date'] = pd.to_datetime(df_transformed['hire_date'])
current_date = pd.Timestamp(datetime.now().date())
df_transformed['tenure_years'] = (current_date - df_transformed['hire_date']).dt.days / 365.25

df_transformed['tenure_years'] = df_transformed['tenure_years'].round(1)

print("Пример обогащенных данных:")
print(df_transformed[['name', 'salary', 'salary_category', 'tenure_years']].head(3))

print("\n9.3")
target_db = "target_analytics.db"
con_tgt = sqlite3.connect(target_db)

df_transformed.to_sql("employees_transformed", con_tgt, if_exists="replace", index=False)
print("Данные успешно записаны в таблицу employees_transformed.")

query_agg = """
    SELECT 
        salary_category, 
        COUNT(*) as emp_count,
        ROUND(AVG(salary), 2) as avg_salary,
        ROUND(AVG(tenure_years), 1) as avg_tenure
    FROM employees_transformed
    GROUP BY salary_category
    ORDER BY avg_salary DESC
"""
df_final_agg = pd.read_sql(query_agg, con_tgt)
print("\nИтоговая агрегация (ETL):")
print(df_final_agg)
con_tgt.close()