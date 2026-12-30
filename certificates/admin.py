from django.contrib import admin
from .models import Certificate


@admin.register(Certificate)
class CertificateAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'registration',
        'issued_by',
        'issued_at',
    )

    list_filter = ('issued_at',)

    search_fields = (
        'registration__student__username',
        'registration__event__title',
        'certificate_id',
    )

    readonly_fields = (
        'certificate_id',
        'issued_at',
    )