from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Service


def home_view(request):
    category = request.GET.get('category', '')
    services = Service.objects.filter(is_available=True).select_related('provider')
    if category:
        services = services.filter(category=category)
    return render(request, 'services/home.html', {
        'services': services,
        'selected_category': category,
        'categories': Service.CATEGORY_CHOICES,
    })


@login_required
def add_service(request):
    if not request.user.is_provider():
        messages.error(request, "Only providers can add services.")
        return redirect('home')

    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        category = request.POST.get('category', 'other')
        price = request.POST.get('price')
        description = request.POST.get('description', '').strip()

        if not name or not price or not description:
            messages.error(request, "All fields are required.")
        else:
            Service.objects.create(
                provider=request.user,
                name=name,
                category=category,
                price=price,
                description=description,
            )
            messages.success(request, f"Service '{name}' added successfully!")
            return redirect('home')

    return render(request, 'services/add_service.html', {
        'categories': Service.CATEGORY_CHOICES
    })
