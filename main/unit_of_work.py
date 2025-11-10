from main.repositories import (
    AirportRepository, AircraftRepository, FlightRepository,
    PassengerRepository, BookingRepository, TicketRepository,
    EmployeeRepository, FlightEmployeeRepository
)

class UnitOfWork:
    def __init__(self):
        self.airports = AirportRepository()
        self.aircraft = AircraftRepository()
        self.flights = FlightRepository()
        self.passengers = PassengerRepository()
        self.bookings = BookingRepository()
        self.tickets = TicketRepository()
        self.employees = EmployeeRepository()
        self.flight_employees = FlightEmployeeRepository()
