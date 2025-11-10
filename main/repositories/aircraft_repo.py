from .base import BaseRepository
from main.models import Aircraft
from django.db.models import Avg

class AircraftRepository(BaseRepository):
    def __init__(self):
        super().__init__(Aircraft)

    def get_by_model(self, model_name):
        return self._model.objects.filter(model=model_name)

    def get_aircraft_avg_capacity_by_manufacturer(self):
        return self._model.objects.values('manufacturer').annotate(
            avg_capacity=Avg('capacity')
        ).order_by('-avg_capacity')
