from django.db.models import Count
from .base import BaseRepository
from main.models import Flight

class FlightRepository(BaseRepository):
    def __init__(self):
        super().__init__(Flight)

    def get_by_airport(self, airport_name):
        return self._model.objects.filter(departure_airport__name=airport_name)

    # метод, що дає агрегований результат (звіт) у вигляді json
    def get_flight_report(self):
        #повертаємо кількість бронювань на кожен рейс
        data = Flight.objects.annotate(bookings_count=Count('booking')).values(
            'id', 'flight_number', 'status', 'bookings_count'
        )
        return list(data)
