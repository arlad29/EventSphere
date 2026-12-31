from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from events.views import EventViewSet
from registrations.views import RegistrationViewSet
from attendance.views import AttendanceViewSet
from certificates.views import (CertificateViewSet,VerifyCertificateView,)
from notifications.views import NotificationViewSet


router = DefaultRouter()

router.register('events', EventViewSet, basename='event')
router.register('registrations', RegistrationViewSet, basename='registration')
router.register('attendance', AttendanceViewSet, basename='attendance')
router.register('certificates', CertificateViewSet, basename='certificate')
router.register(
    'notifications',
    NotificationViewSet,
    basename='notification'
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('api-auth/', include('rest_framework.urls')),

    path(
        'api/verify-certificate/<uuid:certificate_id>/',
        VerifyCertificateView.as_view(),
        name='verify-certificate'
    ),

    path('api/auth/', include('accounts.urls')),
    ]