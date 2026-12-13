
from app.models import Activity
from app.calculator import weekly_cost, yearly_cost, monthly_cost

def make_report(activities: list[Activity], total_cost):
    lines = []
    lines.append(f'\nВартість активностей за     тиждень /   місяць   /  рік')
    lines.append("-" * 60)
    for i, active in enumerate(activities):
        act_week = weekly_cost(active.lesson_price, active.lessons_per_week) 
        act_year = yearly_cost(active.lesson_price, active.lessons_per_week)
        act_month = monthly_cost(active.lesson_price, active.lessons_per_week)
        lines.append(f'{i+1}. {active.activity_name:<22}: {act_week:>4} грн / {act_month:>5} грн / {act_year:>6} грн')

    lines.append('\nЗагальна вартість активностей:')
    lines.append("-" * 60)
    lines.append(f'За тиждень: {total_cost['week']} грн')
    lines.append(f'За місяць:  {total_cost['month']} грн')
    lines.append(f'За рік:     {total_cost['year']} грн')
    lines.append('')
    return "\n".join(lines)




if __name__ == "__main__":
    make_report()