from django.db import models
from .booking import Booking

class Ticket(models.Model):
    seat_number = models.CharField(db_column='SeatNumber', max_length=10)
    price = models.DecimalField(db_column='Price', max_digits=10, decimal_places=2)
    ticket_class = models.CharField(db_column='Class', max_length=20)

    booking_booking_id = models.OneToOneField(Booking, on_delete=models.CASCADE, db_column='BookingID')

    def total_price(self):
        airport_fee = 100
        return self.price + airport_fee

    def __str__(self):
        return f"Ticket {self.seat_number} ({self.ticket_class})"

    class Meta:
        db_table = 'ticket'
