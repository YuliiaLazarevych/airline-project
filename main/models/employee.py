from django.db import models

class Employee(models.Model):
    first_name = models.CharField(db_column='FirstName', max_length=50)
    last_name = models.CharField(db_column='LastName', max_length=50)
    position = models.CharField(db_column='Position', max_length=50)
    phone = models.CharField(db_column='Phone', max_length=20)
    email = models.EmailField(db_column='Email', max_length=100)

    def get_role(self):
        return f"{self.first_name} {self.last_name} — {self.position}"

    def __str__(self):
        return self.get_role()

    class Meta:
        db_table = 'employee'