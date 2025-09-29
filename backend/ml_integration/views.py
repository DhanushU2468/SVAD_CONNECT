import requests
from celery import shared_task
from django.conf import settings
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import ModelVersion, Prediction
from .serializers import ModelVersionSerializer, PredictionSerializer


class PredictView(APIView):
    """
    Submit data for ML prediction (video analysis or medicine advice).
    Calls external PyTorch API (local or Sagemaker).
    """
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        model_type = request.data.get('model_type', 'medicine')  # 'video_svm' or 'medicine_random_forest'
        input_data = request.data.get('input_data', {})

        if not input_data:
            return Response({'error': 'Input data required'}, status=status.HTTP_400_BAD_REQUEST)

        # Call ML API
        ml_response = requests.post(
            f"{settings.ML_API_URL}/predict/{model_type}",
            json={'data': input_data},
            timeout=30
        )

        if ml_response.status_code != 200:
            return Response({'error': 'ML prediction failed'}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        prediction_data = ml_response.json()
        confidence = prediction_data.get('confidence', 0.0)
        output = prediction_data.get('output', {})

        # Save prediction
        prediction = Prediction.objects.create(
            user=request.user,
            model_type=model_type,
            input_data=input_data,
            output=output,
            confidence=confidence
        )

        serializer = PredictionSerializer(prediction)
        return Response(serializer.data, status=status.HTTP_200_OK)

class ListPredictionsView(generics.ListAPIView):
    """
    List user's ML predictions.
    """
    serializer_class = PredictionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Prediction.objects.filter(user=self.request.user).order_by('-timestamp')[:20]

class ModelVersionListView(generics.ListAPIView):
    """
    List available ML model versions.
    """
    serializer_class = ModelVersionSerializer
    permission_classes = [permissions.IsAuthenticated]
    queryset = ModelVersion.objects.all().order_by('-created_at')

@shared_task
def trigger_ml_prediction(consultation_id=None, sensor_id=None):
    """
    Celery task to trigger ML prediction asynchronously (e.g., after consultation or sensor ingest).
    """
    # Placeholder: Fetch data and call PredictView logic
    print(f"Triggered ML for consultation {consultation_id} or sensor {sensor_id}")
    # In production: Use Prediction.objects.create with fetched data
