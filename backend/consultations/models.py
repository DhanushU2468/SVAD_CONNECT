from django.db import models
from users.models import Doctor, User


class Consultation(models.Model):
    """
    Consultation session between user and doctor.
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='consultations')
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, null=True, blank=True, related_name='consultations')
    consultation_type = models.CharField(max_length=20, choices=[('online', 'Online'), ('offline', 'Offline')])
    status = models.CharField(max_length=20, choices=[('pending', 'Pending'), ('in_progress', 'In Progress'), ('completed', 'Completed')], default='pending')
    start_time = models.DateTimeField(auto_now_add=True)
    end_time = models.DateTimeField(null=True, blank=True)
    video_url = models.URLField(blank=True, null=True)  # For cloud storage
    ml_advice = models.JSONField(default=dict, blank=True, null=True)  # ML recommendations
    notes = models.TextField(blank=True)

    def __str__(self):
        return f"Consultation {self.id} - {self.user.username} with {self.doctor.user.username if self.doctor else 'Nearest'}"

class Appointment(models.Model):
    """
    Scheduled appointment for offline consultations.
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='appointments')
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name='appointments')
    scheduled_time = models.DateTimeField()
    location = models.CharField(max_length=200)
    status = models.CharField(max_length=20, choices=[('scheduled', 'Scheduled'), ('confirmed', 'Confirmed'), ('cancelled', 'Cancelled')], default='scheduled')

    def __str__(self):
        return f"Appointment {self.id} - {self.user.username} at {self.scheduled_time}"
