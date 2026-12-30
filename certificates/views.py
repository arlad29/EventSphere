from io import BytesIO

from django.http import HttpResponse
from rest_framework import viewsets
from rest_framework.permissions import BasePermission
from rest_framework.exceptions import ValidationError, PermissionDenied
from rest_framework.decorators import action

from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer

from .models import Certificate
from .serializers import CertificateSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny


class CanManageCertificates(BasePermission):

    def has_permission(self, request, view):
        user = request.user
        return (
            user.is_authenticated
            and (
                user.is_superuser
                or user.role in ['ORGANIZER', 'ADMIN']
            )
        )

    def has_object_permission(self, request, view, obj):
        user = request.user
        return (
            user.is_superuser
            or user.role == 'ADMIN'
            or (
                user.role == 'ORGANIZER'
                and obj.registration.event.organizer_id == user.id
            )
        )


class CertificateViewSet(viewsets.ModelViewSet):

    serializer_class = CertificateSerializer
    permission_classes = [CanManageCertificates]

    def get_queryset(self):
        user = self.request.user

        if user.is_superuser or user.role == 'ADMIN':
            return Certificate.objects.all()

        return Certificate.objects.filter(
            registration__event__organizer=user
        )

    def perform_create(self, serializer):
        registration = serializer.validated_data['registration']

        if not hasattr(registration, 'attendance'):
            raise ValidationError(
                "Attendance has not been recorded for this student."
            )

        if registration.attendance.attendance_status != 'PRESENT':
            raise ValidationError(
                "Certificate can only be issued to students marked PRESENT."
            )

        if Certificate.objects.filter(registration=registration).exists():
            raise ValidationError(
                "A certificate has already been issued for this registration."
            )

        user = self.request.user

        if (
            user.role == 'ORGANIZER'
            and registration.event.organizer_id != user.id
        ):
            raise PermissionDenied(
                "You can only issue certificates for your own events."
            )

        serializer.save(issued_by=user)

    @action(detail=True, methods=['get'], url_path='download')
    def download(self, request, pk=None):

        certificate = self.get_object()

        student = certificate.registration.student
        event = certificate.registration.event

        buffer = BytesIO()

        document = SimpleDocTemplate(
            buffer,
            pagesize=landscape(A4),
            rightMargin=50,
            leftMargin=50,
            topMargin=50,
            bottomMargin=50
        )

        styles = getSampleStyleSheet()

        title_style = ParagraphStyle(
            'CertificateTitle',
            parent=styles['Title'],
            fontSize=30,
            alignment=TA_CENTER,
            spaceAfter=30
        )

        name_style = ParagraphStyle(
            'StudentName',
            parent=styles['Heading1'],
            fontSize=25,
            alignment=TA_CENTER,
            spaceAfter=25
        )

        center_style = ParagraphStyle(
            'CenterText',
            parent=styles['Normal'],
            fontSize=15,
            alignment=TA_CENTER,
            leading=25
        )

        story = [
            Paragraph("EVENTSPHERE", title_style),
            Spacer(1, 20),
            Paragraph("CERTIFICATE OF PARTICIPATION", title_style),
            Spacer(1, 25),
            Paragraph("This certificate is proudly presented to", center_style),
            Spacer(1, 20),
            Paragraph(student.username, name_style),
            Paragraph(
                f"For successfully participating in <b>{event.title}</b>.",
                center_style
            ),
            Spacer(1, 25),
            Paragraph(
                f"Venue: {event.venue}<br/>"
                f"Issue Date: {certificate.issued_at.strftime('%d %B %Y')}<br/>"
                f"Certificate ID: {certificate.certificate_id}",
                center_style
            ),
            Spacer(1, 25),
            Paragraph(
                "Authorized by: EventSphere Administration",
                center_style
            )
        ]

        document.build(story)

        pdf = buffer.getvalue()
        buffer.close()

        response = HttpResponse(
            pdf,
            content_type='application/pdf'
        )

        response['Content-Disposition'] = (
            f'attachment; filename="certificate_{certificate.id}.pdf"'
        )

        return response
class VerifyCertificateView(APIView):

    permission_classes = [AllowAny]

    def get(self, request, certificate_id):

            try:
                certificate = Certificate.objects.select_related(
                'registration__student',
                'registration__event'
            ).get(certificate_id=certificate_id)

                return Response({
                "valid": True,
                "message": "Certificate is authentic.",
                "student": certificate.registration.student.username,
                "event": certificate.registration.event.title,
                "issued_at": certificate.issued_at,
                "certificate_id": str(certificate.certificate_id)
            })

            except Certificate.DoesNotExist:

                return Response({
                "valid": False,
                "message": "Certificate not found or invalid."
            }, status=status.HTTP_404_NOT_FOUND)