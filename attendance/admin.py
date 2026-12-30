from django.contrib import admin
from .models import Attendance


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):

    list_display = (
        'registration',
        'marked_by',
        'attendance_status',
        'marked_at',
    )

    list_filter = ('attendance_status', 'marked_at')

    search_fields = (
        'registration__student__username',
        'registration__event__title',
    )

    ordering = ('-marked_at',)