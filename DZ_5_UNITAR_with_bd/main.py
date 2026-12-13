"""Точка входу. Запуск з кореня проєкту: python main.py
main.py лише з'єднує шари (дані -> логіка -> показ) і ловить помилки."""

#from app.data_loader import load_activity
from app.data_loader_copy import load_activity
from app.report import make_report
from app.calculator import total_cost
from app.config import BASE_DIR
from app.exceptions import DataFileError, ReportError

def main():
   
# 1. Читаємо дані. Якщо файлу немає — пояснюємо людською мовою.
    try:
        activities_from_file = load_activity(BASE_DIR/'data'/'activities.db')
    except DataFileError as error:
        print(f"Помилка завантаження даних: {error}")
        return
    
    except ReportError as error:
        print(f"Помилка: {error}")
        return

# 2. Рахуємо сумарну вартість   
    #print(activities_from_file)                     #[Activity(activity_name='робототехніка', lesson_price=300.0, lessons_per_week=2), Activity(activity_name='плавання', lesson_price=250.0, lessons_per_week=3),...
    total = total_cost(activities_from_file)       #{'week': 3070.0, 'month': 13304, 'year': 159640.0}
    
# 3. Друкуємо звіт    
    print(make_report(activities_from_file, total))


main()