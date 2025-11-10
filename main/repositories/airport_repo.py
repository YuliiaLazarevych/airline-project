from .base import BaseRepository
from main.models import Airport
from django.db.models import Count

class AirportRepository(BaseRepository):
    def __init__(self):
        super().__init__(Airport)

    def get_by_city(self, city_name):
        return self._model.objects.filter(city=city_name)

    def get_airport_flight_count(self):
        return self._model.objects.annotate(
            flight_count=Count('flight')
        ).values('id', 'name', 'code', 'city', 'country', 'flight_count').order_by('-flight_count')
