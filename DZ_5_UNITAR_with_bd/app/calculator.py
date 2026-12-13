
from app.config import WEEKS_IN_YEAR
from app.models import Activity


#Вартість активності на тиждень
def weekly_cost(price, times_per_week):    
    return round(price * times_per_week)

#Вартість активності на рік
def yearly_cost(price, times_per_week):
    return round(price * times_per_week * WEEKS_IN_YEAR)

#Вартість активності на місяць
def monthly_cost(price, times_per_week):
    return round(price * times_per_week * WEEKS_IN_YEAR / 12)

#Сумарна вартість всіх активностій за тиждень, місяць, рік
def total_cost(activities: list[Activity])->dict[str,int| float]:
    total_week = 0
    total_month = 0
    total_year = 0
    for active in activities:    
        price = active.lesson_price
        days = active.lessons_per_week  
        total_week+=weekly_cost(price, days)
        total_month+=monthly_cost(price, days)
        total_year+=yearly_cost(price, days)
    return {
        "week":total_week,
        "month":total_month,
        "year": total_year
    }





# if __name__ == "__main__":
    # print(weekly_cost(200, 5))
    # print(yearly_cost(200, 5))
    # print(monthly_cost(200, 5))
    
