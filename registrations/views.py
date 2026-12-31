
from django.db import IntegrityError, transaction
from django.utils import timezone
from rest_framework import viewsets, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import Registration
from .serializers import RegistrationSerializer
from events.models import Event
from notifications.services import create_notification


class RegistrationViewSet(viewsets.ModelViewSet):

    serializer_class = RegistrationSerializer
    permission_classes = [IsAuthenticated]

    http_method_names = ['get', 'post', 'delete', 'head', 'options']

    def get_queryset(self):
        user = self.request.user

        if user.is_superuser or user.role == 'ADMIN':
            return Registration.objects.all()

        if user.role == 'ORGANIZER':
            return Registration.objects.filter(
                event__organizer=user
            )

        return Registration.objects.filter(student=user)

    def create(self, request, *args, **kwargs):

        if request.user.role != 'STUDENT':
            return Response(
                {'error': 'Only students can register for events.'},
                status=status.HTTP_403_FORBIDDEN
            )

        event_id = request.data.get('event')

        if not event_id:
            return Response(
                {'error': 'Event ID is required.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        with transaction.atomic():
            try:
                event = Event.objects.select_for_update().get(
                    id=event_id,
                    status=Event.Status.PUBLISHED
                )

                if event.registration_deadline <= timezone.now():
                    return Response(
                        {'error': 'Registration deadline has passed.'},
                        status=status.HTTP_400_BAD_REQUEST
                    )

                if Registration.objects.filter(
                    event=event,
                    student=request.user,
                    status=Registration.Status.REGISTERED
                ).exists():
                    return Response(
                        {'error': 'You are already registered.'},
                        status=status.HTTP_400_BAD_REQUEST
                    )

                registered_count = Registration.objects.filter(
                    event=event,
                    status=Registration.Status.REGISTERED
                ).count()

                if registered_count >= event.capacity:
                    return Response(
                        {'error': 'Event capacity is full.'},
                        status=status.HTTP_400_BAD_REQUEST
                    )

                registration = Registration.objects.create(
                    student=request.user,
                    event=event
                )

                create_notification(
                    user=request.user,
                    title='Event Registration Successful',
                    message=(
                        f'You have successfully registered for '
                        f'the event: {event.title}.'
                    ),
                    notification_type='REGISTRATION',
                    event=event
                )

                serializer = self.get_serializer(registration)

                return Response(
                    serializer.data,
                    status=status.HTTP_201_CREATED
                )

            except Event.DoesNotExist:
                return Response(
                    {'error': 'Published event not found.'},
                    status=status.HTTP_404_NOT_FOUND
                )

            except IntegrityError:
                return Response(
                    {'error': 'Duplicate registration is not allowed.'},
                    status=status.HTTP_400_BAD_REQUEST
                )
