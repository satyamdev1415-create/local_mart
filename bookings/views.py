from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Booking
from services.models import Service


@login_required
def book_service(request, id):
    service = get_object_or_404(Service, id=id)

    if request.user.is_provider():
        messages.error(request, "Providers cannot book services.")
        return redirect('home')

    if request.method == 'POST':
        date = request.POST.get('date')
        time = request.POST.get('time')
        note = request.POST.get('note', '')

        if not date or not time:
            messages.error(request, "Please provide date and time.")
            return render(request, 'bookings/book.html', {'service': service})

        Booking.objects.create(
            user=request.user,
            service=service,
            date=date,
            time=time,
            note=note,
        )
        messages.success(request, f"Booking for '{service.name}' placed successfully!")
        return redirect('my_bookings')

    return render(request, 'bookings/book.html', {'service': service})


@login_required
def my_bookings(request):
    if request.user.is_provider():
        bookings = Booking.objects.filter(service__provider=request.user).select_related('user', 'service')
    else:
        bookings = Booking.objects.filter(user=request.user).select_related('service')
    return render(request, 'bookings/my_bookings.html', {'bookings': bookings})


@login_required
def update_booking_status(request, id):
    """Provider updates booking status."""
    booking = get_object_or_404(Booking, id=id)

    if booking.service.provider != request.user:
        messages.error(request, "Not authorized.")
        return redirect('my_bookings')

    new_status = request.POST.get('status')
    if new_status in ['accepted', 'completed', 'cancelled']:
        booking.status = new_status
        booking.save()
        messages.success(request, f"Booking status updated to '{new_status}'.")

    return redirect('my_bookings')
