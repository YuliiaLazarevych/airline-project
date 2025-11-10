from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
import pandas as pd

from .serializers import AircraftSerializer, AirportSerializer, BookingSerializer, EmployeeSerializer, FlightSerializer, FlightEmployeeSerializer, PassengerSerializer, TicketSerializer
from .repositories import AircraftRepository, AirportRepository, BookingRepository, EmployeeRepository, FlightEmployeeRepository, FlightRepository, PassengerRepository, TicketRepository


class FlightReportView(APIView): #викликаємо агрегований клас, який виводить к-ть бронювань на рейс
    permission_classes = [IsAuthenticated]
    def get(self, request):
        repo = FlightRepository()
        report = repo.get_flight_report()
        return Response(report)

class AircraftViewSet(viewsets.ModelViewSet):
    queryset = AircraftRepository().get_all()
    serializer_class = AircraftSerializer

class AirportViewSet(viewsets.ModelViewSet):
    queryset = AirportRepository().get_all()
    serializer_class = AirportSerializer

class BookingViewSet(viewsets.ModelViewSet):
    queryset = BookingRepository().get_all()
    serializer_class = BookingSerializer

class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = EmployeeRepository().get_all()
    serializer_class = EmployeeSerializer

class FlightViewSet(viewsets.ModelViewSet):
    queryset = FlightRepository().get_all()
    serializer_class = FlightSerializer

class FlightEmployeeViewSet(viewsets.ModelViewSet):
    queryset = FlightEmployeeRepository().get_all()
    serializer_class = FlightEmployeeSerializer

class PassengerViewSet(viewsets.ModelViewSet):
    queryset = PassengerRepository().get_all()
    serializer_class = PassengerSerializer

class TicketViewSet(viewsets.ModelViewSet):
    queryset = TicketRepository().get_all()
    serializer_class = TicketSerializer

class PassengerBookingCountView(APIView):
    def get(self, request):
        repo = PassengerRepository()
        data = repo.get_passenger_avg_ticket_price()
        df = pd.DataFrame(list(data))
        return Response(df.to_dict(orient='records'))

class BookingStatusStatsView(APIView):
    def get(self, request):
        repo = BookingRepository()
        data = repo.get_booking_status_stats()
        df = pd.DataFrame(list(data))
        return Response(df.to_dict(orient='records'))

class AircraftAvgBookingsView(APIView):
    def get(self, request):
        repo = AircraftRepository()
        data = repo.get_aircraft_avg_capacity_by_manufacturer()
        df = pd.DataFrame(list(data))
        return Response(df.to_dict(orient='records'))

class AirportFlightCountView(APIView):
    def get(self, request):
        repo = AirportRepository()
        data = repo.get_airport_flight_count()
        df = pd.DataFrame(list(data))
        return Response(df.to_dict(orient='records'))

class EmployeeFlightCountView(APIView):
    def get(self, request):
        repo = EmployeeRepository()
        data = repo.get_employee_flight_count()
        df = pd.DataFrame(list(data))
        return Response(df.to_dict(orient='records'))

class TicketClassAvgPriceView(APIView):
    def get(self, request):
        repo = TicketRepository()
        data = repo.get_ticket_class_avg_price()
        df = pd.DataFrame(list(data))
        return Response(df.to_dict(orient='records'))

class TicketStatsView(APIView):
    def get(self, request):
        repo = TicketRepository()
        data = repo.get_all()
        df = pd.DataFrame(list(data.values()))

        stats = {
            'mean': df['price'].mean(),
            'median': df['price'].median(),
            'min': df['price'].min(),
            'max': df['price'].max()
        }

        grouped = df.groupby('ticket_class')['price'].mean().reset_index()

        return Response({
            'stats': stats,
            'grouped_by_class': grouped.to_dict(orient='records')
        })
