from django.db import models

class Airport(models.Model):
    name = models.CharField(db_column='Name', max_length=100)
    code = models.CharField(db_column='Code', max_length=10)
    city = models.CharField(db_column='City', max_length=50)
    country = models.CharField(db_column='Country', max_length=50)

    def __str__(self):
        return f"{self.name} ({self.code}, {self.city}, {self.country})"

    class Meta:
        db_table = 'airport'
