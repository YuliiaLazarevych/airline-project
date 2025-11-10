from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import AircraftViewSet, AirportViewSet, BookingViewSet, EmployeeViewSet, FlightEmployeeViewSet, \
    FlightViewSet, PassengerViewSet, TicketViewSet, FlightReportView, PassengerBookingCountView, BookingStatusStatsView, \
    AircraftAvgBookingsView, AirportFlightCountView, EmployeeFlightCountView, TicketClassAvgPriceView, TicketStatsView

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
    path('flights/report/', FlightReportView.as_view(), name='flight-report'),
    path('analytics/passenger-booking-count/', PassengerBookingCountView.as_view()),
    path('analytics/booking-status-stats/', BookingStatusStatsView.as_view()),
    path('analytics/aircraft-avg-bookings/', AircraftAvgBookingsView.as_view()),
    path('analytics/airport-flight-count/', AirportFlightCountView.as_view()),
    path('analytics/employee-flight-count/', EmployeeFlightCountView.as_view()),
    path('analytics/ticket-class-avg-price/', TicketClassAvgPriceView.as_view()),
    path('analytics/ticket-stats/', TicketStatsView.as_view()),
    #path('dashboard/v1/', dashboard_view, name='dashboard_v1'),
    #path('dashboard/v2/', dashboard_view, name='dashboard_v2'),
    path('', include(router.urls)),
]












