from django.urls import path
from . import views

urlpatterns = [
    # Aircraft
    path('aircraft', views.aircraft_list, name='aircraft_list'),
    path('aircraft/<int:pk>', views.aircraft_detail, name='aircraft_detail'),
    path('aircraft/edit/<int:pk>', views.aircraft_edit, name='aircraft_edit'),
    path('aircraft/new/', views.aircraft_edit, name='aircraft_new'),
    path('aircraft/delete/<int:pk>/', views.aircraft_delete, name='aircraft_delete'),

    # Airport
    path('airports', views.airport_list, name='airports_list'),
    path('airports/<int:pk>', views.airport_detail, name='airport_detail'),
    path('airports/edit/<int:pk>', views.airport_edit, name='airport_edit'),
    path('airports/new/', views.airport_edit, name='airport_new'),
    path('airports/delete/<int:pk>/', views.airport_delete, name='airport_delete'),

    # Booking
    path('bookings', views.booking_list, name='bookings_list'),
    path('bookings/<int:pk>', views.booking_detail, name='booking_detail'),
    path('bookings/edit/<int:pk>', views.booking_edit, name='booking_edit'),
    path('bookings/new/', views.booking_edit, name='booking_new'),
    path('bookings/delete/<int:pk>/', views.booking_delete, name='booking_delete'),

    # Employee
    path('employees/', views.employee_list, name='employee_list'),
    path('employees/<int:pk>/', views.employee_detail, name='employee_detail'),
    path('employees/edit/<int:pk>/', views.employee_edit, name='employee_edit'),
    path('employees/new/', views.employee_edit, name='employee_new'),
    path('employees/delete/<int:pk>/', views.employee_delete, name='employee_delete'),

    # Flight
    path('flights/', views.flight_list, name='flight_list'),
    path('flights/<int:pk>/', views.flight_detail, name='flight_detail'),
    path('flights/edit/<int:pk>/', views.flight_edit, name='flight_edit'),
    path('flights/new/', views.flight_edit, name='flight_new'),
    path('flights/delete/<int:pk>/', views.flight_delete, name='flight_delete'),

    # Passenger
    path('passengers/', views.passenger_list, name='passenger_list'),
    path('passengers/<int:pk>/', views.passenger_detail, name='passenger_detail'),
    path('passengers/edit/<int:pk>/', views.passenger_edit, name='passenger_edit'),
    path('passengers/new/', views.passenger_edit, name='passenger_new'),
    path('passengers/delete/<int:pk>/', views.passenger_delete, name='passenger_delete'),

    # Ticket
    path('tickets/', views.ticket_list, name='ticket_list'),
    path('tickets/<int:pk>/', views.ticket_detail, name='ticket_detail'),
    path('tickets/edit/<int:pk>/', views.ticket_edit, name='ticket_edit'),
    path('tickets/new/', views.ticket_edit, name='ticket_new'),
    path('tickets/delete/<int:pk>/', views.ticket_delete, name='ticket_delete'),

    path('external/', views.external_films_view, name='external_films_view'),
    path('external/delete/<int:film_id>/', views.delete_external_film, name='delete_external_film'),

]
