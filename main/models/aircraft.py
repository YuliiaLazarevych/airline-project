from django.db import models
from .airport import Airport

class Aircraft(models.Model):
    model = models.CharField(db_column='Model', max_length=50)
    capacity = models.IntegerField(db_column='Capacity')
    manufacturer = models.CharField(db_column='Manufacturer', max_length=50)

    airport_airport_id = models.ForeignKey(Airport, on_delete=models.SET_NULL, null=True, blank=True, db_column='Airport_AirportID')

    def __str__(self):
        return f"{self.model} ({self.capacity} seats)"

    class Meta:
        db_table = 'aircraft'

