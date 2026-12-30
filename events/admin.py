from django.contrib import admin
from .models import Event


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'venue',
        'start_date',
        'registration_deadline',
        'capacity',
        'organizer',
        'status',
    )

    list_filter = ('status', 'start_date')

    search_fields = ('title', 'venue', 'description')

    ordering = ('-start_date',)