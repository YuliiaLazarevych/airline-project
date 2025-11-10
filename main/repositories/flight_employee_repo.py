from .base import BaseRepository
from main.models import FlightEmployee

class FlightEmployeeRepository(BaseRepository):
    def __init__(self):
        super().__init__(FlightEmployee)

    def get_by_flight(self, flight_id):
        return self._model.objects.filter(flight_id=flight_id)
