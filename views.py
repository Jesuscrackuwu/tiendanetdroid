"""
Core — Vistas

Maneja las páginas estáticas del sitio: inicio y contacto.
"""

from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt
from products.models import Product, Category
from .models import Review


def home(request):
    """Página de inicio con productos destacados y categorías."""
    featured_products = Product.objects.filter(
        is_active=True, is_featured=True
    ).select_related('category')[:6]

    recent_products = Product.objects.filter(
        is_active=True
    ).select_related('category').order_by('-created_at')[:8]

    categories = Category.objects.filter(is_active=True).order_by('order')
    approved_reviews = Review.objects.filter(is_approved=True)[:6]

    context = {
        'featured_products': featured_products,
        'recent_products': recent_products,
        'categories': categories,
        'approved_reviews': approved_reviews,
        'page_title': 'NETDROIDVPS — Potencia Digital Sin Límites',
        'meta_description': 'Servidores VPS, hosting premium y soluciones tecnológicas de alto rendimiento para tu negocio digital.',
    }
    return render(request, 'core/home.html', context)


def contact(request):
    """Página de contacto con formulario y mapa."""
    context = {
        'page_title': 'Contacto — NETDROIDVPS',
        'meta_description': 'Contáctanos para cualquier consulta sobre nuestros servicios de hosting y servidores VPS.',
    }
    return render(request, 'core/contact.html', context)


@require_POST
def submit_review(request):
    """Recibe y guarda la reseña enviada por el usuario."""
    name = request.POST.get('name', '').strip()
    email = request.POST.get('email', '').strip()
    stars = request.POST.get('stars', '5')
    message = request.POST.get('message', '').strip()
    service = request.POST.get('service', '').strip()

    errors = {}
    if not name:
        errors['name'] = 'El nombre es requerido.'
    if not message or len(message) < 10:
        errors['message'] = 'El mensaje debe tener al menos 10 caracteres.'
    try:
        stars = int(stars)
        if stars < 1 or stars > 5:
            raise ValueError
    except (TypeError, ValueError):
        errors['stars'] = 'Selecciona una calificación.'

    if errors:
        return JsonResponse({'success': False, 'errors': errors}, status=400)

    Review.objects.create(
        name=name,
        email=email,
        stars=stars,
        message=message,
        service=service,
        is_approved=False,  # Pendiente de moderación
    )
    return JsonResponse({
        'success': True,
        'message': '¡Gracias por tu reseña! Será publicada tras revisión.',
    })


def reviews_page(request):
    """Página dedicada de opiniones de clientes."""
    all_reviews = Review.objects.filter(is_approved=True)
    context = {
        'all_reviews': all_reviews,
        'page_title': 'Opiniones de Clientes — NETDROIDVPS',
        'meta_description': 'Lee las opiniones reales de cientos de clientes sobre nuestros servicios VPS, Gemini Pro, Hosting, Automatización y Diseño Web.',
    }
    return render(request, 'core/reviews.html', context)
