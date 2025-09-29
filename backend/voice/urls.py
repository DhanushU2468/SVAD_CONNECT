from django.urls import path

from . import views

urlpatterns = [
    path('webhook/', views.DialogflowWebhookView.as_view(), name='dialogflow_webhook'),
    path('sessions/', views.VoiceSessionListView.as_view(), name='voice_sessions'),
    path('sessions/<str:session_id>/logs/', views.VoiceIntentLogListView.as_view(), name='voice_intent_logs'),
]
