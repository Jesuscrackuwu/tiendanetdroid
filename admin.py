"""Core — Admin"""

from django.contrib import admin
from .models import Review


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('name', 'stars', 'service', 'is_approved', 'created_at')
    list_filter = ('is_approved', 'stars')
    list_editable = ('is_approved',)
    search_fields = ('name', 'message', 'service')
    readonly_fields = ('created_at',)
    ordering = ('-created_at',)
