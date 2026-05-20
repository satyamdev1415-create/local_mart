from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # Web
    path('', include('services.urls')),
    path('', include('bookings.web_urls')),
    path('accounts/', include('accounts.urls')),

    # API
    path('api/', include('api.urls')),
]
