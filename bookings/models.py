from django.db import models
from accounts.models import User
from services.models import Service


class Booking(models.Model):
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='user_bookings')
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name='bookings')

    date = models.DateField()
    time = models.TimeField()
    note = models.TextField(blank=True, help_text="Optional note from user")

    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} → {self.service.name} [{self.status}]"
