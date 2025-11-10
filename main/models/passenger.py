from django.db import models

class Passenger(models.Model):
    first_name = models.CharField(db_column='FirstName', max_length=50)
    last_name = models.CharField(db_column='LastName', max_length=50)
    passport_number = models.CharField(db_column='PassportNumber', max_length=20)
    phone = models.CharField(db_column='Phone', max_length=20)
    email = models.EmailField(db_column='Email', max_length=100)

    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    def __str__(self):
        return self.full_name()

    class Meta:
        db_table = 'passenger'
