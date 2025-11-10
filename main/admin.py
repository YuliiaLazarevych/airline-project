# Register your models here.

from django.contrib import admin
from .models import Airport, Aircraft, Flight, Booking, Passenger, Ticket, Employee, FlightEmployee

admin.site.register(Airport)
admin.site.register(Aircraft)
admin.site.register(Flight)
admin.site.register(Booking)
admin.site.register(Passenger)
admin.site.register(Ticket)
admin.site.register(Employee)
admin.site.register(FlightEmployee)
