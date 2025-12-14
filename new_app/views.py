import requests
from django.shortcuts import render, get_object_or_404, redirect

# Create your views here.
from main.models import Aircraft, Airport, Booking, Employee, Flight, Passenger, Ticket
from .forms import AircraftForm, AirportForm, BookingForm, EmployeeForm, FlightForm, PassengerForm, TicketForm

# Aircraft
def aircraft_list(request):
    aircraft = Aircraft.objects.all()
    return render(request, 'new_app/aircraft/aircraft_list.html', {'aircraft': aircraft})

def aircraft_detail(request, pk):
    aircraft = get_object_or_404(Aircraft, pk=pk)
    return render(request, 'new_app/aircraft/aircraft_detail.html', {'aircraft': aircraft})

def aircraft_edit(request, pk=None):
    aircraft = Aircraft.objects.get(pk=pk) if pk else None
    form = AircraftForm(request.POST or None, instance=aircraft)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('aircraft_list')
    return render(request, 'new_app/aircraft/aircraft_form.html', {'form': form})

def aircraft_delete(request, pk):
    aircraft = get_object_or_404(Aircraft, pk=pk)
    if request.method == 'POST':
        aircraft.delete()
        return redirect('aircraft_list')
    return render(request, 'new_app/aircraft/aircraft_confirm_delete.html', {'aircraft': aircraft})

# Airport
def airport_list(request):
    airports = Airport.objects.all()
    return render(request, 'new_app/airports/airport_list.html', {'airports': airports})

def airport_detail(request, pk):
    airport = get_object_or_404(Airport, pk=pk)
    return render(request, 'new_app/airports/airport_detail.html', {'airport': airport})

def airport_edit(request, pk=None):
    airport = Airport.objects.get(pk=pk) if pk else None
    form = AirportForm(request.POST or None, instance=airport)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('airport_list')
    return render(request, 'new_app/airports/airport_form.html', {'form': form})

def airport_delete(request, pk):
    airport = get_object_or_404(Airport, pk=pk)
    if request.method == 'POST':
        airport.delete()
        return redirect('airport_list')
    return render(request, 'new_app/airports/airport_confirm_delete.html', {'airport': airport})

# Booking
def booking_list(request):
    bookings = Booking.objects.all()
    return render(request, 'new_app/bookings/booking_list.html', {'bookings': bookings})

def booking_detail(request, pk):
    booking = get_object_or_404(Booking, pk=pk)
    return render(request, 'new_app/bookings/booking_detail.html', {'booking': booking})

def booking_edit(request, pk=None):
    booking = Booking.objects.get(pk=pk) if pk else None
    form = BookingForm(request.POST or None, instance=booking)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('booking_list')
    return render(request, 'new_app/bookings/booking_form.html', {'form': form})

def booking_delete(request, pk):
    booking = get_object_or_404(Booking, pk=pk)
    if request.method == 'POST':
        booking.delete()
        return redirect('booking_list')
    return render(request, 'new_app/bookings/booking_confirm_delete.html', {'booking': booking})

# Employee
def employee_list(request):
    employees = Employee.objects.all()
    return render(request, 'new_app/employees/employee_list.html', {'employees': employees})

def employee_detail(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    return render(request, 'new_app/employees/employee_detail.html', {'employee': employee})

def employee_edit(request, pk=None):
    employee = Employee.objects.get(pk=pk) if pk else None
    form = EmployeeForm(request.POST or None, instance=employee)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('employee_list')
    else:
        form = EmployeeForm(instance=employee)
    return render(request, 'new_app/employees/employee_form.html', {'form': form})

def employee_delete(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    if request.method == 'POST':
        employee.delete()
        return redirect('employee_list')
    return render(request, 'new_app/employees/employee_confirm_delete.html', {'employee': employee})

# Flight
def flight_list(request):
    flights = Flight.objects.all()
    return render(request, 'new_app/flights/flight_list.html', {'flights': flights})

def flight_detail(request, pk):
    flight = get_object_or_404(Flight, pk=pk)
    return render(request, 'new_app/flights/flight_detail.html', {'flight': flight})

def flight_edit(request, pk=None):
    flight = Flight.objects.get(pk=pk) if pk else None
    form = FlightForm(request.POST or None, instance=flight)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('flight_list')
    return render(request, 'new_app/flights/flight_form.html', {'form': form})

def flight_delete(request, pk):
    flight = get_object_or_404(Flight, pk=pk)
    if request.method == 'POST':
        flight.delete()
        return redirect('flight_list')
    return render(request, 'new_app/flights/flight_confirm_delete.html', {'flight': flight})

# Passenger
def passenger_list(request):
    passengers = Passenger.objects.all()
    return render(request, 'new_app/passengers/passenger_list.html', {'passengers': passengers})

def passenger_detail(request, pk):
    passenger = get_object_or_404(Passenger, pk=pk)
    return render(request, 'new_app/passengers/passenger_detail.html', {'passenger': passenger})

def passenger_edit(request, pk=None):
    passenger = Passenger.objects.get(pk=pk) if pk else None
    form = PassengerForm(request.POST or None, instance=passenger)
    if request.method == 'POST' or form.is_valid():
        form.save()
        return redirect('passenger_list')
    else:
        form = PassengerForm(instance=passenger)
    return render(request, 'new_app/passengers/passenger_form.html', {'form': form})

def passenger_delete(request, pk):
    passenger = get_object_or_404(Passenger, pk=pk)
    if request.method == 'POST':
        passenger.delete()
        return redirect('passenger_list')
    return render(request, 'new_app/passengers/passenger_confirm_delete.html', {'passenger': passenger})

# Ticket
def ticket_list(request):
    tickets = Ticket.objects.all()
    return render(request, 'new_app/tickets/ticket_list.html', {'tickets': tickets})

def ticket_detail(request, pk):
    ticket = get_object_or_404(Ticket, pk=pk)
    return render(request, 'new_app/tickets/ticket_detail.html', {'ticket': ticket})

def ticket_edit(request, pk=None):
    ticket = Ticket.objects.get(pk=pk) if pk else None
    form = TicketForm(request.POST or None, instance=ticket)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('ticket_list')
    return render(request, 'new_app/tickets/ticket_form.html', {'form': form})

def ticket_delete(request, pk):
    ticket = get_object_or_404(Ticket, pk=pk)
    if request.method == 'POST':
        ticket.delete()
        return redirect('ticket_list')
    return render(request, 'new_app/tickets/ticket_confirm_delete.html', {'ticket': ticket})


API_BASE_URL = "http://127.0.0.1:8001/api/films/"
API_AUTH = ("test", "1234")

def external_films_view(request):
    try:
        response = requests.get(API_BASE_URL, auth=API_AUTH)
        films = response.json() if response.status_code == 200 else []
    except:
        films = []
    return render(request, 'new_app/external_list.html', {'films': films})

def delete_external_film(request, film_id):
    if request.method == "POST":
        requests.delete(f"{API_BASE_URL}{film_id}/", auth=API_AUTH)
    return redirect('external_films_view')