from django.db import models
from .flight import Flight
from .passenger import Passenger

class Booking(models.Model):
    class BookingStatus(models.TextChoices):
        PENDING = 'PENDING', 'Pending'
        CONFIRMED = 'CONFIRMED', 'Confirmed'
        CANCELLED = 'CANCELLED', 'Cancelled'

    booking_date = models.DateTimeField(db_column='BookingDate')
    status = models.CharField(
        db_column='Status',
        max_length=10,
        choices=BookingStatus.choices,
        default=BookingStatus.PENDING
    )

    flight_flight_id = models.ForeignKey(Flight, on_delete=models.CASCADE,  db_column='Flight_FlightID')
    passenger_passenger_id = models.ForeignKey(Passenger, on_delete=models.SET_NULL, null=True, blank=True,  db_column='Passenger_PassengerID')

    def __str__(self):
        return f"Booking #{self.id} on {self.booking_date}"

    class Meta:
        db_table = 'booking'
