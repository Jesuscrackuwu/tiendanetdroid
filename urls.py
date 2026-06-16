"""Core — URLs"""

from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.home, name='home'),
    path('contacto/', views.contact, name='contact'),
    path('resena/', views.submit_review, name='submit_review'),
    path('opiniones/', views.reviews_page, name='reviews_page'),
]
