from django.db import models
from .airport import Airport
from .aircraft import Aircraft

class Flight(models.Model):
    class FlightStatus(models.TextChoices):
        SCHEDULED = 'SCHEDULED', 'Scheduled'
        DELAYED = 'DELAYED', 'Delayed'
        DEPARTED = 'DEPARTED', 'Departed'
        ARRIVED = 'ARRIVED', 'Arrived'
        CANCELLED = 'CANCELLED', 'Cancelled'

    flight_number = models.CharField(db_column='FlightNumber', max_length=20)
    departure_time = models.DateTimeField(db_column='DepartureTime')
    arrival_time = models.DateTimeField(db_column='ArrivalTime')
    status = models.CharField(
        db_column='Status',
        max_length=10,
        choices=FlightStatus.choices,
        default=FlightStatus.SCHEDULED
    )

    airport_airport_id = models.ForeignKey(Airport, on_delete=models.CASCADE, db_column='Airport_AirportID')
    aircraft_aircraft_id = models.ForeignKey(Aircraft, on_delete=models.CASCADE, db_column='Aircraft_AircraftID1')

    def __str__(self):
        return f"Flight {self.flight_number}, status: {self.status}"

    class Meta:
        db_table = 'flight'
