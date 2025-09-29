from django.urls import path

from . import views

urlpatterns = [
    path('predict/', views.PredictView.as_view(), name='predict'),
    path('predictions/', views.ListPredictionsView.as_view(), name='list_predictions'),
    path('models/', views.ModelVersionListView.as_view(), name='model_versions'),
]
