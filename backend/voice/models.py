from consultations.models import Consultation
from django.contrib.postgres.fields import JSONField
from django.db import models
from users.models import User


class VoiceSession(models.Model):
    """
    Voice interaction session with Dialogflow.
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='voice_sessions')
    consultation = models.ForeignKey(Consultation, on_delete=models.CASCADE, null=True, blank=True, related_name='voice_sessions')
    session_id = models.CharField(max_length=100, unique=True)  # Dialogflow session ID
    start_time = models.DateTimeField(auto_now_add=True)
    end_time = models.DateTimeField(null=True, blank=True)
    transcript = models.TextField(blank=True)  # Full conversation transcript
    intent = models.CharField(max_length=100, blank=True)  # Last detected intent
    confidence = models.FloatField(null=True, blank=True)

    def __str__(self):
        return f"Voice Session {self.session_id} for {self.user.username}"

class VoiceIntentLog(models.Model):
    """
    Log of detected intents and responses from Dialogflow.
    """
    session = models.ForeignKey(VoiceSession, on_delete=models.CASCADE, related_name='intent_logs')
    intent_name = models.CharField(max_length=100)
    parameters = JSONField(default=dict)  # e.g., {'symptom': 'headache', 'severity': 'high'}
    response_text = models.TextField(blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Intent {self.intent_name} in session {self.session.session_id}"
