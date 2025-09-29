from consultations.models import Consultation
from django.contrib.postgres.fields import JSONField
from django.db import models
from sensors.models import SensorData
from users.models import User


class Prediction(models.Model):
    """
    ML/DL predictions from PyTorch models.
    Linked to consultations or sensor data.
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='predictions')
    consultation = models.ForeignKey(Consultation, on_delete=models.CASCADE, null=True, blank=True, related_name='predictions')
    sensor_data = models.ForeignKey(SensorData, on_delete=models.CASCADE, null=True, blank=True, related_name='predictions')
    model_type = models.CharField(max_length=50)  # e.g., 'video_svm', 'medicine_random_forest'
    input_data = JSONField()  # Raw input (e.g., video features, symptoms)
    output = JSONField()  # Prediction result (e.g., {'anomaly_detected': True, 'confidence': 0.85})
    confidence = models.FloatField(null=True, blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Prediction {self.id} for {self.user.username} - {self.model_type}"

class ModelVersion(models.Model):
    """
    Track versions of deployed PyTorch models (for Sagemaker integration).
    """
    name = models.CharField(max_length=100)  # e.g., 'video_analyzer_v1'
    version = models.CharField(max_length=20)
    sagemaker_endpoint = models.URLField(blank=True, null=True)
    accuracy = models.FloatField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} v{self.version}"
