import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'DjangoProject.settings')
django.setup()

from main.models import Passenger, Airport, Flight

#додавання нового пасажира
new_passenger = Passenger.objects.create(
    passenger_id=1009,
    first_name='T1',
    last_name='P1',
    passport_number='12422',
    phone='12213',
    email='try4@example.com'
)
print("Додано пасажира:", new_passenger.first_name, new_passenger.passport_number)

#вивід усіх аеропортів
print("\n Список аеропортів:")
for airport in Airport.objects.all():
    print(f" - {airport.name} ({airport.code}) — {airport.city}, {airport.country}")

#вивід рейсів зі статусом 'Scheduled'
print("\nЗаплановані рейси:")
scheduled_flights = Flight.objects.filter(status='Scheduled')
for flight in scheduled_flights:
    print(f" - Рейс {flight.flight_number}: {flight.departure_time} → {flight.arrival_time}")
