from rest_framework import serializers
from .models import Booking


class BookingSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source='user.username', read_only=True)
    service_name = serializers.CharField(source='service.name', read_only=True)

    class Meta:
        model = Booking
        fields = ['id', 'user', 'user_name', 'service', 'service_name',
                  'date', 'time', 'note', 'status', 'created_at']
        read_only_fields = ['id', 'user', 'status', 'created_at']

    def validate(self, data):
        from django.utils import timezone
        import datetime
        today = timezone.now().date()
        if data.get('date') and data['date'] < today:
            raise serializers.ValidationError({'date': 'Booking date cannot be in the past.'})
        return data
