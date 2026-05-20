from django.urls import path
from .views import home_view, add_service

urlpatterns = [
    path('', home_view, name='home'),
    path('add-service/', add_service, name='add_service'),
]
