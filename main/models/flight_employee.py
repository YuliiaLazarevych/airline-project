from django.db import models
from .flight import Flight
from .employee import Employee

class FlightEmployee(models.Model):
    flight_flight_id = models.ForeignKey(Flight, on_delete=models.CASCADE,  db_column='Flight_FlightID', null=True)
    employee_employee_id = models.ForeignKey(Employee, on_delete=models.CASCADE, db_column='Employee_EmployeeID', null=True)

    def __str__(self):
        return f"{self.employee_employee_id} assigned to {self.flight_flight_id}"

    class Meta:
        db_table = 'flight_employee'
