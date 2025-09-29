from django.urls import path

from . import views

urlpatterns = [
    path('create/', views.CreateConsultationView.as_view(), name='create_consultation'),
    path('list/', views.ListConsultationsView.as_view(), name='list_consultations'),
    path('nearest-doctors/', views.NearestDoctorView.as_view(), name='nearest_doctors'),
    path('appointment/create/', views.CreateAppointmentView.as_view(), name='create_appointment'),
    path('<int:pk>/join/', views.JoinConsultationView.as_view(), name='join_consultation'),
]
