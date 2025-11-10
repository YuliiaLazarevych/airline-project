from .base import BaseRepository
from main.models import Passenger
from django.db.models import Avg

class PassengerRepository(BaseRepository):
    def __init__(self):
        super().__init__(Passenger)

    def get_by_email(self, email):
        return self._model.objects.filter(email=email)

    def get_passenger_avg_ticket_price(self):
        return self._model.objects.annotate(
            avg_price=Avg('booking__ticket__price')
        ).values('id', 'first_name', 'last_name', 'avg_price').order_by('-avg_price')
