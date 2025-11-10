from django import forms
from main.models import Employee
from main.models import Airport
from main.models import Aircraft
from main.models import Booking
from main.models import Ticket
from main.models import Flight
from main.models import Passenger


class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ['first_name', 'last_name', 'position', 'phone', 'email']

class PassengerForm(forms.ModelForm):
    class Meta:
        model = Passenger
        fields = ['first_name', 'last_name', 'passport_number', 'phone', 'email']

class AircraftForm(forms.ModelForm):
    class Meta:
        model = Aircraft
        fields = ['model', 'capacity', 'manufacturer']

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['status', 'booking_date']

class TicketForm(forms.ModelForm):
    class Meta:
        model = Ticket
        fields = ['seat_number', 'price', 'ticket_class']

class FlightForm(forms.ModelForm):
    class Meta:
        model = Flight
        fields = ['flight_number', 'departure_time', 'arrival_time', 'status']

class AirportForm(forms.ModelForm):
    class Meta:
        model = Airport
        fields = ['name', 'code', 'city', 'country']