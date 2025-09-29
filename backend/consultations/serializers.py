from rest_framework import serializers
from users.serializers import DoctorProfileSerializer, UserProfileSerializer

from .models import Appointment, Consultation


class ConsultationSerializer(serializers.ModelSerializer):
    """
    Serializer for consultation sessions.
    """
    user = UserProfileSerializer(read_only=True)
    doctor = DoctorProfileSerializer(read_only=True)

    class Meta:
        model = Consultation
        fields = ('id', 'user', 'doctor', 'consultation_type', 'status', 'start_time', 'end_time', 'video_url', 'ml_advice', 'notes')
        read_only_fields = ('start_time', 'status', 'ml_advice')

    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)

class AppointmentSerializer(serializers.ModelSerializer):
    """
    Serializer for appointments.
    """
    user = UserProfileSerializer(read_only=True)
    doctor = DoctorProfileSerializer(read_only=True)

    class Meta:
        model = Appointment
        fields = ('id', 'user', 'doctor', 'scheduled_time', 'location', 'status')
        read_only_fields = ('status',)

    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)
