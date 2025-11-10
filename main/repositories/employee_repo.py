from .base import BaseRepository
from main.models import Employee
from django.db.models import Count

class EmployeeRepository(BaseRepository):
    def __init__(self):
        super().__init__(Employee)

    def get_by_role(self, role):
        return self._model.objects.filter(position=role)

    def get_employee_flight_count(self):
        return self._model.objects.annotate(
            flight_count=Count('flightemployee')
        ).values('id', 'first_name', 'last_name', 'position', 'flight_count').order_by('-flight_count')
