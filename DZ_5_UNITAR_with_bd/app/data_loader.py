"""ШАР ДАНИХ: читає файл і перетворює рядки на об'єкти Activity.
Тільки тут програма знає, що дані лежать саме в CSV."""

import csv
from pathlib import Path
from app.exceptions import DataFileError, InvalidRowError
from app.models import Activity

def load_activity(path: Path) -> list[Activity]:
    """Повертає (добрі записи, попередження про пропущені рядки)."""
    activities = []
    try:        
        with open(path, encoding="utf-8") as file:
            reader = csv.DictReader(file)
            if reader.fieldnames is None:
                raise InvalidRowError(f"Порожній файл або відсутній заголовок: {path}")
            for line_num,row in enumerate(reader,start=2):
                if any(value is None for value in row.values()):
                    raise InvalidRowError(f"Рядок {line_num}: пропущені дані (неповний рядок)")
                
                try:
                    activity = Activity(
                        activity_name=row["назва"],
                        lesson_price=float(row["ціна_грн"]),
                        lessons_per_week=int(row["днів_на_тиждень"]),
                    )
                except ValueError as error:
                    raise InvalidRowError(f"Рядок {line_num}: невірний тип даних у числових полях") from error
                    
                activities.append(activity)
                #print(activity)

    except FileNotFoundError as error:
         # Перекладаємо технічну помилку на мову нашої програми і передаємо вище
         raise DataFileError(f"Файл не знайдено: {path}") from error 
    except KeyError as error:
        raise InvalidRowError(f"Пропущений стовпець у CSV: {error}") from error
    
    return activities    
        
if __name__ == "__main__":
    load_activity('data/activities.csv')
