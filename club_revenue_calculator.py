
import sqlite3
from pathlib import Path
import pandas as pd

DB_FILE = Path(__file__).resolve().parent / 'club_revenue.db'

#SQL-схема бази
SСHEMA = """
DROP TABLE IF EXISTS teacher_subjects;
DROP TABLE IF EXISTS teachers;
DROP TABLE IF EXISTS subjects;
DROP TABLE IF EXISTS teacher_levels;

--Викладачі та локації
CREATE TABLE teachers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name  TEXT NOT NULL UNIQUE,
    location TEXT NOT NULL
);

--Предмети, ціна за заняття, кількість занять за тиждень
CREATE TABLE subjects (
    id INTEGER PRIMARY KEY AUTOINCREMENT ,
    name TEXT NOT NULL UNIQUE,
    price_per_lesson INTEGER NOT NULL,
    times_per_week INTEGER NOT NULL
);

--Залежна таблиця викладач-предмет, кількість дітей
CREATE TABLE teacher_subjects (
    teacher_id INTEGER NOT NULL REFERENCES teachers(id),
    subject_id INTEGER NOT NULL REFERENCES subjects(id),
    children_count INTEGER NOT NULL,
    PRIMARY KEY (teacher_id, subject_id)
);

--Таблиця внеску викладача відповідно до виручки за місяць
CREATE TABLE teacher_levels (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    level  TEXT NOT NULL UNIQUE,
    upper_limit INTEGER NOT NULL
);
"""

#Для заповнення таблиць
teachers_data = [
    # Центр (5 викладачів)
    ("Мороз Наталля", "Центр"),
    ("Узенченко Кристина", "Центр"),
    ("Нахрап Віолета", "Центр"),
    ("Шевчук Катерина", "Центр"),
    ("Поляков Олександр", "Центр"),

    # Павлове Поле (5 викладачів)
    ("Бойко Антон", "Павлове Поле"),
    ("Лелека Зінаїда", "Павлове Поле"),
    ("Коваленко Олег", "Павлове Поле"),
    ("Кравченко Дмитро", "Павлове Поле"),
    ("Гончаренко Марія", "Павлове Поле"),

    # Салтівка (5 викладачів)
    ("Савченко Ірина", "Салтівка"),
    ("Мельник Андрій", "Салтівка"),
    ("Ткаченко Наталія", "Салтівка"),
    ("Бондаренко Максим", "Салтівка"),
    ("Лисенко Юлія", "Салтівка"),
    ("Попко Ксенія", "Салтівка")
]

subjects_data = [
    ("Робототехніка", 350, 2),
    ("Садочок неповного дня", 500, 5),
    ("Математика", 300, 2),
    ("Англійська мова", 300, 2),
    ("Тхеквондо", 150, 3),
    ("Футбол", 100, 3),
    ("Футбік", 200, 3),
    ("Малювання", 150, 1),
    ("Шахи", 200, 1),
    ("Логіка", 300, 1),
    ("Акторська майстерність", 150, 2),
    ("Програмування Scratch", 300, 2),
    ("Кераміка та ліплення", 250, 1),
]

teacher_subjects_data = [
    # Центр
    (1, 1, 12),   # Мороз Наталля -> Робототехніка (12)
    (1, 9, 6),    # Мороз Наталля -> Шахи (6)
    (1, 12, 9),   # Мороз Наталля -> Програмування Scratch (9)
    (2, 2, 10),   # Узенченко Кристина -> Садочок неповного дня (10)
    (2, 4, 12),   # Узенченко Кристина -> Англійська мова (12)
    (2, 8, 9),    # Узенченко Кристина -> Малювання (9)
    (2, 13, 10),  # Узенченко Кристина -> Кераміка та ліплення (10)
    (3, 5, 12),   # Нахрап Віолета -> Тхеквондо (12)
    (3, 11, 12),  # Нахрап Віолета -> Акторська майстерність (12)
    (4, 3, 10),   # Шевчук Катерина -> Математика (10)
    (4, 10, 12),  # Шевчук Катерина -> Логіка (12)
    (5, 6, 15),   # Поляков Олександр -> Футбол (15)
    (5, 7, 12),   # Поляков Олександр -> Футбік (12)

    # Павлове Поле
    (6, 1, 15),   # Бойко Антон -> Робототехніка (15)
    (6, 9, 10),   # Бойко Антон -> Шахи (10)
    (6, 12, 9),   # Бойко Антон -> Програмування Scratch (9)
    (7, 2, 10),   # Лелека Зінаїда -> Садочок неповного дня (10)
    (7, 4, 12),   # Лелека Зінаїда -> Англійська мова (12)
    (7, 8, 9),    # Лелека Зінаїда -> Малювання (9)
    (7, 13, 10),  # Лелека Зінаїда -> Кераміка та ліплення (10)
    (8, 5, 12),   # Коваленко Олег -> Тхеквондо (12)
    (8, 11, 12),  # Коваленко Олег -> Акторська майстерність (12)
    (9, 3, 10),   # Кравченко Дмитро -> Математика (10)
    (9, 10, 11),  # Кравченко Дмитро -> Логіка (11)
    (10, 6, 15),  # Гончаренко Марія -> Футбол (15)
    (10, 7, 12),  # Гончаренко Марія -> Футбік (12)

    # Салтівка
    (11, 1, 10),  # Савченко Ірина -> Робототехніка (10)
    (11, 9, 9),   # Савченко Ірина -> Шахи (9)
    (11, 12, 9),  # Савченко Ірина -> Програмування Scratch (9)
    (12, 2, 10),  # Мельник Андрій -> Садочок неповного дня (10)
    (12, 4, 12),  # Мельник Андрій -> Англійська мова (12)
    (12, 8, 9),   # Мельник Андрій -> Малювання (9)
    (12, 13, 10), # Мельник Андрій -> Кераміка та ліплення (10)
    (13, 5, 12),  # Ткаченко Наталія -> Тхеквондо (12)
    (13, 11, 12), # Ткаченко Наталія -> Акторська майстерність (12)
    (14, 3, 10),  # Бондаренко Максим -> Математика (10)
    (14, 10, 12), # Бондаренко Максим -> Логіка (12)
    (15, 6, 15),  # Лисенко Юлія -> Футбол (15)
    # (15, 7, 12),  # Лисенко Юлія -> Футбік (12) Делаю пустое поле для Футбік Салтовка
]

teacher_levels_data = [
    ("Неповна включеність", 20000),
    ("Викладач базового рівня", 30000),
    ("Викладач стабільного рівня", 50000),
    ("Топ-викладач",65000),
    ("Лідер", 10000000),
]

def main():
    with sqlite3.connect(DB_FILE) as conn:
        conn.execute("PRAGMA foreign_keys = ON")
        conn.row_factory = sqlite3.Row
        cur = conn.cursor()
        cur.executescript(SСHEMA)

#заповнення таблиць
        cur.executemany(
            'INSERT INTO teachers (name, location) VALUES (?,?)', teachers_data,)
        cur.executemany(
            'INSERT INTO subjects (name, price_per_lesson, times_per_week) VALUES (?,?,?)', subjects_data,)
        conn.executemany(
            "INSERT INTO teacher_subjects (teacher_id, subject_id, children_count) VALUES (?, ?, ?)", teacher_subjects_data,)
        conn.executemany(
            "INSERT INTO teacher_levels (level, upper_limit) VALUES (?, ?)", teacher_levels_data,)
   
    conn.commit()
    conn.close()
    print("Готово:", DB_FILE.name)
    with sqlite3.connect(DB_FILE) as conn:
       conn.execute("PRAGMA foreign_keys = ON")
       for table in ('teachers','subjects','teacher_subjects','teacher_levels'):       
            n = conn.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
            print(f"{table}: {n} рядків")

    print() 
    # Крок D. Python.
    # виконайте два свої запити через pd.read_sql_query і надрукуйте результати.    
    #Значення в умови передавайте через ? і params=(…).
    subject = "Математика"
    children_matem = pd.read_sql_query("""
            SELECT s.name AS subject, SUM(ts.children_count)AS children_count  
            FROM teacher_subjects AS ts
            JOIN subjects AS s ON s.id = subject_id
            WHERE s.name = ?
        """,conn, params=(subject,))
    print(children_matem.to_string(index=False))
    print()

    location_count_teacher = pd.read_sql_query("""SELECT location, COUNT(*) AS count_teacher FROM teachers
    GROUP BY location""",conn)
    print(location_count_teacher.to_string(index=False))
    print()

if __name__ == "__main__":
    main()

# 'DELETE FROM students WHERE grade=MIN(grade)'