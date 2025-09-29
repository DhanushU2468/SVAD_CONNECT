import requests  # For Dialogflow API calls if needed
from celery import shared_task
from django.conf import settings
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import VoiceIntentLog, VoiceSession
from .serializers import VoiceIntentLogSerializer, VoiceSessionSerializer


class DialogflowWebhookView(APIView):
    """
    Webhook for Dialogflow fulfillment.
    Handles intents like 'request_consultation', 'ask_medicine', triggers backend actions/ML.
    """
    permission_classes = []  # Public for Dialogflow

    def post(self, request):
        # Parse Dialogflow request
        req_data = request.data
        session_id = req_data.get('session', '').split('/')[-1]
        intent_name = req_data.get('queryResult', {}).get('intent', {}).get('displayName', '')
        parameters = req_data.get('queryResult', {}).get('parameters', {})
        user_id = parameters.get('user_id')  # Assume passed from frontend

        # Create or get voice session
        session, created = VoiceSession.objects.get_or_create(
            session_id=session_id,
            defaults={'user_id': user_id}  # Link to user if provided
        )

        # Log intent
        intent_log = VoiceIntentLog.objects.create(
            session=session,
            intent_name=intent_name,
            parameters=parameters,
            response_text='Placeholder response'  # Generate based on intent
        )

        # Handle specific intents
        response_text = 'How can I help?'
        if intent_name == 'request_consultation':
            # Trigger consultation creation
            response_text = 'Connecting you to a doctor. Please wait.'
            # e.g., create_consultation.delay(user_id)
        elif intent_name == 'ask_medicine':
            # Trigger ML advice
            symptoms = parameters.get('symptoms', [])
            if symptoms:
                # Call ML API
                ml_response = requests.post(f"{settings.ML_API_URL}/predict/medicine", json={'symptoms': symptoms})
                if ml_response.status_code == 200:
                    advice = ml_response.json().get('advice', 'Consult a doctor.')
                    response_text = f"Based on your symptoms, {advice}"
                else:
                    response_text = 'Unable to provide advice right now.'
            # Log ML prediction

        # Dialogflow response format
        fulfillment_response = {
            'fulfillmentText': response_text,
            'fulfillmentMessages': [{'text': {'text': [response_text]}}],
            'source': 'svad_connect_backend'
        }

        # Update session transcript
        session.transcript += f"User: {req_data.get('queryResult', {}).get('queryText', '')} | Bot: {response_text}\n"
        session.intent = intent_name
        session.save()

        return Response(fulfillment_response, status=status.HTTP_200_OK)

class VoiceSessionListView(generics.ListAPIView):
    """
    List user's voice sessions.
    """
    serializer_class = VoiceSessionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return VoiceSession.objects.filter(user=self.request.user).order_by('-start_time')

class VoiceIntentLogListView(generics.ListAPIView):
    """
    List intent logs for a session.
    """
    serializer_class = VoiceIntentLogSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        session_id = self.kwargs.get('session_id')
        return VoiceIntentLog.objects.filter(session__session_id=session_id, session__user=self.request.user).order_by('timestamp')

@shared_task
def process_voice_intent(intent_log_id):
    """
    Celery task for async voice processing (e.g., integrate with ML for advice).
    """
    log = VoiceIntentLog.objects.get(id=intent_log_id)
    # Placeholder: Analyze intent for ML trigger
    print(f"Processed voice intent: {log.intent_name}")
