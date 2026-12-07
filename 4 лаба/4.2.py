import sqlite3
import pandas as pd
import os

DB_PATH = "Students.db"

if not os.path.exists(DB_PATH):
    raise FileNotFoundError(f"Файл {DB_PATH} не найден. Положите его в папку со скриптом.")

con = sqlite3.connect(DB_PATH)
df_students = pd.read_sql("SELECT * FROM Students", con)
print("Исходная таблица Students:")
print(df_students)

current_max_id = df_students['Student_id'].max() if not df_students.empty else 0

new_students = pd.DataFrame({
    "Student_id":   [current_max_id + 1, current_max_id + 2, current_max_id + 3],
    "Student_name": ["Иван Иванов", "Петр Петров", "Анна Смирнова"],
    "School_id":    [1, 2, 3]
})

new_students.to_sql("Students", con, if_exists="append", index=False)
print("\nДобавлены 3 новых студента.")

df_cars = pd.DataFrame({
    "Car": ["Lada Vesta", "Toyota Camry", "BMW X5"],
    "Student_id": [current_max_id + 1, current_max_id + 2, current_max_id + 3]
})

df_cars.to_sql("Cars", con, if_exists="replace", index=False)
print("\nТаблица Cars создана и заполнена.")
query_join = """
    SELECT S.Student_name, C.Car
    FROM Students S
    JOIN Cars C ON S.Student_id = C.Student_id
"""
df_result = pd.read_sql(query_join, con)
print("\nРезультат объединения (Студенты и их авто):")
print(df_result)

df_result.to_excel("task2.xlsx", index=False)
print("\nДанные успешно сохранены в файл task2.xlsx")
con.close()