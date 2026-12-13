"""ШАР ДАНИХ: читає файл і перетворює рядки на об'єкти Activity.
Тільки тут програма знає, що дані лежать саме в CSV."""


from pathlib import Path
from app.exceptions import DataFileError, InvalidRowError
from app.models import Activity
import pandas as pd
import sqlite3


def load_activity(db_path: Path) -> list[Activity]:
    activities = []
    db_file = Path(db_path)

    if not db_file.exists():
        raise DataFileError(f"Файл БД не знайдено: {db_file}")
    try:
        conn = sqlite3.connect(db_path)
        try:
            df=pd.read_sql_query(
                'SELECT назва,ціна_грн,днів_на_тиждень FROM activities',conn
            )
        finally:
            conn.close()
    except (sqlite3.Error, pd.errors.DatabaseError) as error:
        raise DataFileError(f"Помилка читання БД {db_path}: {error}") from error

    if df.empty:
        return activities
    
    for line_num, row in enumerate(df.to_dict(orient="records"), start=2):
        try:
            activity = Activity(
                activity_name=row["назва"],
                lesson_price=float(row["ціна_грн"]),
                lessons_per_week=int(row["днів_на_тиждень"]),
            )
        except KeyError as error:
            raise InvalidRowError(f"Пропущений стовпець у таблиці: {error}") from error
        except (ValueError, TypeError) as error:
            raise InvalidRowError(
                f"Рядок {line_num}: невірний тип даних у числових полях"
            ) from error
        activities.append(activity)
    
    return activities    
        
if __name__ == "__main__":
    print(load_activity('data/activities.db'))