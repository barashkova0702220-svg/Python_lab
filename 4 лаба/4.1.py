import sqlite3
import os

DB_PATH = "test.db"
if os.path.exists(DB_PATH):
    os.remove(DB_PATH)
con = sqlite3.connect(DB_PATH)
cur = con.cursor()

cur.executescript("""
CREATE TABLE School (
    School_Id INTEGER NOT NULL PRIMARY KEY,
    School_Name TEXT NOT NULL,
    Place_Count INTEGER NOT NULL);

INSERT INTO School (School_Id, School_Name, Place_Count) VALUES
('1', 'Протон', 200),
('2', 'Преспектива', 300),
('3', 'Спектр', 400),
('4', 'Содружество', 500);

CREATE TABLE Teacher (
    Teacher_Id INTEGER NOT NULL PRIMARY KEY,
    Teacher_Name TEXT NOT NULL,
    School_Id INTEGER NOT NULL,
    Joining_Date TEXT NOT NULL,
    Speciality TEXT NOT NULL,
    Salary INTEGER NOT NULL,
    Experience INTEGER);

INSERT INTO Teacher (Teacher_Id, Teacher_Name, School_Id, Joining_Date, Speciality, Salary, Experience) VALUES
('101', 'Галина', '1', '2021-2-10', 'Физик', '40000', NULL),
('102', 'Мария', '1', '2018-07-23', 'Химик', '20000', NULL),
('103', 'Ольга', '2', '2022-05-19', 'Информатик', '25000', NULL),
('104', 'Полина', '2', '2017-12-28', 'Физик', '28000', NULL),
('105', 'Лидия', '3', '2015-06-04', 'Информатик', '42000', NULL),
('106', 'Анастасия', '3', '2019-09-11', 'Трудовик', '30000', NULL),
('107', 'Ирина', '4', '2020-08-21', 'Информатик', '32000', NULL),
('108', 'Виктория', '4', '2017-10-17', 'Географ', '30000', NULL);
""")
con.commit()
print("Версия SQLite:", sqlite3.sqlite_version)
cur.execute("""
UPDATE Teacher
SET Experience = CAST(strftime('%Y','now') AS INTEGER)
                - CAST(substr(Joining_Date,1,4) AS INTEGER)
""")
con.commit()

print("\n1.4A")

for sid, sname, pc in cur.execute(
        "SELECT School_Id, School_Name, Place_Count FROM School"):
    print(f"ID школы: {sid}")
    print(f"Название школы: {sname}")
    print(f"Количество мест: {pc}")
    print("-" * 30)

for row in cur.execute("""
        SELECT Teacher_Id, Teacher_Name, School_Id, Joining_Date,
               Speciality, Salary, Experience
        FROM Teacher"""):
    tid, tname, sch, jd, spec, sal, exp = row
    print(f"ID Учителя: {tid}")
    print(f"Имя учителя: {tname}")
    print(f"ID школы: {sch}")
    print(f"Дата начала работы: {jd}")
    print(f"Специализация: {spec}")
    print(f"Зарплата: {sal}")
    print(f"Опыт работы: {exp}")
    print("-" * 30)

print("\n1.4Б")
for row in cur.execute("""
        SELECT T.Teacher_Id, T.Teacher_Name, T.School_Id, S.School_Name,
               T.Joining_Date, T.Speciality, T.Salary, T.Experience
        FROM Teacher T
        JOIN School S ON T.School_Id = S.School_Id"""):
    tid, tname, sch_id, sch_name, jd, spec, sal, exp = row
    print(f"ID Учителя: {tid}")
    print(f"Имя учителя: {tname}")
    print(f"ID школы: {sch_id}")
    print(f"Название школы: {sch_name}")
    print(f"Дата начала работы: {jd}")
    print(f"Специализация: {spec}")
    print(f"Зарплата: {sal}")
    print(f"Опыт работы: {exp}")
    print("-" * 30)
con.close()