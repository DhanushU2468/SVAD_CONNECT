from celery import shared_task  # For async processing
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Device, SensorData
from .serializers import DeviceSerializer, SensorDataSerializer


class SensorDataCreateView(generics.CreateAPIView):
    """
    Ingest sensor data from IoT devices/booth.
    Triggers async processing for ML/cloud analysis.
    """
    serializer_class = SensorDataSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        instance = serializer.save(user=self.request.user)
        # Trigger async task for processing (e.g., send to cloud/ML)
        process_sensor_data.delay(instance.id)

class ListSensorDataView(generics.ListAPIView):
    """
    List user's recent sensor data.
    """
    serializer_class = SensorDataSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return SensorData.objects.filter(user=self.request.user).order_by('-timestamp')[:50]  # Last 50 readings

class DeviceRegisterView(generics.CreateAPIView):
    """
    Register a new IoT device for the user.
    """
    serializer_class = DeviceSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class DeviceListView(generics.ListAPIView):
    """
    List user's registered devices.
    """
    serializer_class = DeviceSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Device.objects.filter(user=self.request.user)

@shared_task
def process_sensor_data(sensor_id):
    """
    Celery task to process sensor data (e.g., upload to cloud, run ML).
    Placeholder: Mark as processed and log.
    """
    sensor = SensorData.objects.get(id=sensor_id)
    sensor.processed = True
    sensor.save()
    # In production: Call ML API, store in Mongo, etc.
    print(f"Processed sensor data {sensor_id}")
