from consultations.serializers import ConsultationSerializer
from rest_framework import serializers
from users.serializers import UserProfileSerializer

from .models import VoiceIntentLog, VoiceSession


class VoiceSessionSerializer(serializers.ModelSerializer):
    """
    Serializer for voice sessions.
    """
    user = UserProfileSerializer(read_only=True)
    consultation = ConsultationSerializer(read_only=True)

    class Meta:
        model = VoiceSession
        fields = ('id', 'user', 'consultation', 'session_id', 'start_time', 'end_time', 'transcript', 'intent', 'confidence')
        read_only_fields = ('start_time', 'end_time', 'transcript', 'intent', 'confidence')

    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)

class VoiceIntentLogSerializer(serializers.ModelSerializer):
    """
    Serializer for voice intent logs.
    """
    session = VoiceSessionSerializer(read_only=True)

    class Meta:
        model = VoiceIntentLog
        fields = ('id', 'session', 'intent_name', 'parameters', 'response_text', 'timestamp')
        read_only_fields = ('timestamp',)
