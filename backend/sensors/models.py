from django.contrib.postgres.fields import \
    JSONField  # For flexible sensor data; Mongo integration later
from django.db import models
from users.models import User


class SensorData(models.Model):
    """
    IoT sensor data from user booth/hardware.
    Stored in Postgres for now; migrate to Mongo for high-volume unstructured data.
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sensor_data')
    sensor_type = models.CharField(max_length=50)  # e.g., 'heart_rate', 'temperature', 'camera'
    value = JSONField()  # e.g., {'heart_rate': 80, 'timestamp': '2023-...'}
    timestamp = models.DateTimeField(auto_now_add=True)
    processed = models.BooleanField(default=False)  # For ML/cloud processing flag

    def __str__(self):
        return f"Sensor {self.sensor_type} for {self.user.username} at {self.timestamp}"

class Device(models.Model):
    """
    Registered hardware devices/IoT sensors.
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='devices')
    device_id = models.CharField(max_length=100, unique=True)
    device_type = models.CharField(max_length=50)  # e.g., 'booth_camera', 'wearable'
    location = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)
    last_seen = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Device {self.device_id} for {self.user.username}"
