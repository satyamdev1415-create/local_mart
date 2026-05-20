from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import (
    RegisterAPI, ProfileAPI,
    ServiceListAPI, ServiceDetailAPI,
    BookingListAPI, BookingDetailAPI,
)

urlpatterns = [
    # Auth
    path('auth/register/', RegisterAPI.as_view(), name='api_register'),
    path('auth/login/', TokenObtainPairView.as_view(), name='api_login'),
    path('auth/refresh/', TokenRefreshView.as_view(), name='api_token_refresh'),
    path('auth/profile/', ProfileAPI.as_view(), name='api_profile'),

    # Services
    path('services/', ServiceListAPI.as_view(), name='api_services'),
    path('services/<int:pk>/', ServiceDetailAPI.as_view(), name='api_service_detail'),

    # Bookings
    path('bookings/', BookingListAPI.as_view(), name='api_bookings'),
    path('bookings/<int:pk>/', BookingDetailAPI.as_view(), name='api_booking_detail'),
]
