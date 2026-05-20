from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail
from .models import Booking


@receiver(post_save, sender=Booking)
def send_booking_email(sender, instance, created, **kwargs):
    
    if created:
        provider_email = instance.service.provider.email
        if provider_email:
            send_mail(
                subject="New Booking Request - LocalMart",
                message=(
                    f"Hello {instance.service.provider.username},\n\n"
                    f"You have a new booking request!\n\n"
                    f"Service: {instance.service.name}\n"
                    f"Customer: {instance.user.username}\n"
                    f"Date: {instance.date}\n"
                    f"Time: {instance.time}\n"
                    f"Note: {instance.note or 'None'}\n\n"
                    "Login to LocalMart to accept or decline."
                ),
                from_email="satyamray940@gmail.com",
                recipient_list=[provider_email],
                fail_silently=True,
            )


@receiver(post_save, sender=Booking)
def send_status_update_email(sender, instance, created, **kwargs):
   
    if not created:  
        user_email = instance.user.email
        if user_email and instance.status in ['accepted', 'cancelled', 'completed']:
            status_messages = {
                'accepted': 'Great news! Your booking has been accepted.',
                'cancelled': 'Your booking has been cancelled.',
                'completed': 'Your booking is marked as completed. Thank you!',
            }
            send_mail(
                subject=f"Booking {instance.status.title()} - LocalMart",
                message=(
                    f"Hello {instance.user.username},\n\n"
                    f"{status_messages[instance.status]}\n\n"
                    f"Service: {instance.service.name}\n"
                    f"Date: {instance.date}\n"
                    f"Time: {instance.time}\n\n"
                    "Thank you for using LocalMart."
                ),
                from_email="satyamray940@gmail.com",
                recipient_list=[user_email],
                fail_silently=True,
            )
