from django.urls import path
from .views import book_service, my_bookings, update_booking_status

urlpatterns = [
    path('book-service/<int:id>/', book_service, name='book_service'),
    path('my-bookings/', my_bookings, name='my_bookings'),
    path('update-booking/<int:id>/', update_booking_status, name='update_booking_status'),
]
