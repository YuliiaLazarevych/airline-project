from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import AircraftViewSet, AirportViewSet, BookingViewSet, EmployeeViewSet, FlightEmployeeViewSet, \
    FlightViewSet, PassengerViewSet, TicketViewSet, FlightReportView, PassengerBookingCountView, BookingStatusStatsView, \
    AircraftAvgBookingsView, AirportFlightCountView, EmployeeFlightCountView, TicketClassAvgPriceView, TicketStatsView, \
    DashboardView, PerformanceView

router = DefaultRouter()
router.register(r'aircraft', AircraftViewSet)
router.register(r'airports', AirportViewSet)
router.register(r'bookings', BookingViewSet)
router.register(r'employees', EmployeeViewSet)
router.register(r'flights-employees', FlightEmployeeViewSet)
router.register(r'flights', FlightViewSet)
router.register(r'passengers', PassengerViewSet)
router.register(r'tickets', TicketViewSet)


urlpatterns = [
    path('admin/', admin.site.urls),
    path('flights/report/', FlightReportView.as_view(), name='flight-report'),
    path('analytics/passenger-booking-count/', PassengerBookingCountView.as_view()),
    path('analytics/booking-status-stats/', BookingStatusStatsView.as_view()),
    path('analytics/aircraft-avg-bookings/', AircraftAvgBookingsView.as_view()),
    path('analytics/airport-flight-count/', AirportFlightCountView.as_view()),
    path('analytics/employee-flight-count/', EmployeeFlightCountView.as_view()),
    path('analytics/ticket-class-avg-price/', TicketClassAvgPriceView.as_view()),
    path('analytics/ticket-stats/', TicketStatsView.as_view()),
    path('', include('new_app.urls')),
    path('dashboard/', DashboardView.as_view(), name='dashboard'),
path('performance/', PerformanceView.as_view(), name='performance'),
    path('', include(router.urls)),
]












