from consultations.serializers import ConsultationSerializer
from rest_framework import serializers
from sensors.serializers import SensorDataSerializer
from users.serializers import UserProfileSerializer

from .models import ModelVersion, Prediction


class PredictionSerializer(serializers.ModelSerializer):
    """
    Serializer for ML predictions.
    """
    user = UserProfileSerializer(read_only=True)
    consultation = ConsultationSerializer(read_only=True)
    sensor_data = SensorDataSerializer(read_only=True)

    class Meta:
        model = Prediction
        fields = ('id', 'user', 'consultation', 'sensor_data', 'model_type', 'input_data', 'output', 'confidence', 'timestamp')
        read_only_fields = ('user', 'timestamp')

    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)

class ModelVersionSerializer(serializers.ModelSerializer):
    """
    Serializer for ML model versions.
    """
    class Meta:
        model = ModelVersion
        fields = ('id', 'name', 'version', 'sagemaker_endpoint', 'accuracy', 'created_at')
        read_only_fields = ('created_at',)
