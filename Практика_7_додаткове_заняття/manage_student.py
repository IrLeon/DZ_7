#Створіть таблицю students (id, name, group_name, grade) і:
# 1 додайте 5 студенток
# 2 виведіть тих, у кого оцінка вища за 75
# 3 підвищте оцінку на 5 усім у групі «А»
# 4 видаліть студентку з найнижчою оцінкою

import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "student_grades.db"

conn= sqlite3.connect(DB_PATH)
conn.row_factory = sqlite3.Row
cur = conn.cursor()

#Створіть таблицю students (id, name, group_name, grade)
cur.execute("DROP TABLE IF EXISTS students");
cur.execute("""    
    CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL UNIQUE,
        group_name TEXT NOT NULL,
        grade INTEGER NOT NULL
        );
""")

# 1 додайте 5 студенток
students_add = [
    ("Олена Коваль", "А", 88),
    ("Ірина Мельник", "А", 72),
    ("Марія Шевченко", "Б", 91),
    ("Софія Бондар", "А", 64),
    ("Анна Ткаченко", "В", 79),
]
cur.executemany('INSERT INTO students (name, group_name, grade)' 
                'VALUES (?,?,?)', students_add,)

# 2 виведіть тих, у кого оцінка вища за 75
mark = 75
cur.execute('SELECT id, name, group_name, grade FROM students ' 
                'WHERE grade>?',(mark,),)
for row in cur.fetchall():
    print(row['id'], row['name'], row['group_name'], row['grade'])

# 3 підвищте оцінку на 5 усім у групі «А»

cur.execute('UPDATE students SET grade=grade+5 WHERE group_name=?',('А',),)
print('Змінено рядків:', cur.rowcount)

# 4 видаліть студентку з найнижчою оцінкою
cur.execute('SELECT id, MIN(grade) FROM students')
row = cur.fetchone()
id_with_min_grade = row["id"]
cur.execute('DELETE FROM students WHERE id=?',(id_with_min_grade,) )


cur.execute(
    "SELECT * FROM students")
for row in cur.fetchall():
    print(row['id'], row['name'], row['group_name'], row['grade'])

conn.commit()
conn.close()

# 'DELETE FROM students WHERE grade=MIN(grade)'