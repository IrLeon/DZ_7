"""МОДЕЛЬ: як виглядає один запис у нашій програмі."""
from dataclasses import dataclass


@dataclass
class Activity:
    activity_name: str
    lesson_price: float
    lessons_per_week: int
