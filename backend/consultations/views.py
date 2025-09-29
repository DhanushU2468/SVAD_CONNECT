from django.contrib.gis.geos import \
    Point  # For geolocation; requires django.contrib.gis
from django.contrib.gis.measure import D  # For distance calculations
from django.db.models import Q
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from users.models import Doctor

from .models import Appointment, Consultation
from .serializers import AppointmentSerializer, ConsultationSerializer


class CreateConsultationView(generics.CreateAPIView):
    """
    Create a new consultation session (online or offline).
    """
    serializer_class = ConsultationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class ListConsultationsView(generics.ListAPIView):
    """
    List user's consultations.
    """
    serializer_class = ConsultationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Consultation.objects.filter(user=self.request.user).order_by('-start_time')

class NearestDoctorView(APIView):
    """
    Retrieve nearest doctors based on user location.
    Assumes location is stored as 'lat,long' string; in production, use geopy or AWS Location.
    """
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        user_location = request.user.location  # e.g., '12.9716,77.5946' for Bangalore
        if not user_location:
            return Response({'error': 'User location not set'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            lat, lon = map(float, user_location.split(','))
            user_point = Point(lon, lat, srid=4326)
            # Simple distance filter (within 50km); requires PostGIS extension for Postgres
            doctors = Doctor.objects.filter(
                location__isnull=False,
                is_online=True
            ).annotate(
                distance=D('location_point', user_point)  # Assume location_point GeoPointField added later
            ).filter(distance__lt=D(km=50)).order_by('distance')[:5]
        except ValueError:
            # Fallback: simple text match
            doctors = Doctor.objects.filter(
                location__icontains=user_location.split(',')[0]
            ).filter(is_online=True)[:5]

        doctor_data = [{'id': d.id, 'name': d.user.get_full_name(), 'specialty': d.specialty, 'location': d.location} for d in doctors]
        return Response({'nearest_doctors': doctor_data}, status=status.HTTP_200_OK)

class CreateAppointmentView(generics.CreateAPIView):
    """
    Schedule an offline appointment with a doctor.
    """
    serializer_class = AppointmentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class JoinConsultationView(APIView):
    """
    Doctor joins a consultation (updates status, generates WebRTC signaling placeholder).
    """
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, pk):
        try:
            consultation = Consultation.objects.get(pk=pk, doctor__user=request.user)
            consultation.status = 'in_progress'
            consultation.save()
            # Placeholder for WebRTC signaling (e.g., generate offer/answer via Twilio or custom)
            signaling_data = {'webrtc_offer': 'placeholder_offer', 'room_id': f'room_{pk}'}
            return Response({'status': 'joined', 'signaling': signaling_data}, status=status.HTTP_200_OK)
        except Consultation.DoesNotExist:
            return Response({'error': 'Consultation not found or not authorized'}, status=status.HTTP_404_NOT_FOUND)
