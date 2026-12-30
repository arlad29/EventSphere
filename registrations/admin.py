from django.contrib import admin
from .models import Registration


@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):

    list_display = (
        'student',
        'event',
        'registration_date',
        'status',
    )

    list_filter = ('status', 'registration_date')

    search_fields = (
        'student__username',
        'event__title',
    )

    ordering = ('-registration_date',)