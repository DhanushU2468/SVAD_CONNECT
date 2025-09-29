from rest_framework import serializers
from users.serializers import UserProfileSerializer

from .models import Device, SensorData


class SensorDataSerializer(serializers.ModelSerializer):
    """
    Serializer for IoT sensor data ingestion.
    """
    user = UserProfileSerializer(read_only=True)

    class Meta:
        model = SensorData
        fields = ('id', 'user', 'sensor_type', 'value', 'timestamp', 'processed')
        read_only_fields = ('user', 'timestamp', 'processed')

    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)

class DeviceSerializer(serializers.ModelSerializer):
    """
    Serializer for device registration and management.
    """
    user = UserProfileSerializer(read_only=True)

    class Meta:
        model = Device
        fields = ('id', 'user', 'device_id', 'device_type', 'location', 'is_active', 'last_seen')
        read_only_fields = ('user', 'last_seen')
