from .base import BaseRepository
from main.models import Booking
from django.db.models import Count

class BookingRepository(BaseRepository):
    def __init__(self):
        super().__init__(Booking)

    def get_by_passenger(self, passenger_id):
        return self._model.objects.filter(passenger__id=passenger_id)

    def get_booking_status_stats(self):
        return self._model.objects.values('status').annotate(
            count=Count('id')
        ).order_by('-count')
