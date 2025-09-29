from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView

from . import views

urlpatterns = [
    path('register/', views.UserRegistrationView.as_view(), name='user_register'),
    path('doctor/register/', views.DoctorRegistrationView.as_view(), name='doctor_register'),
    path('login/', views.UserLoginView.as_view(), name='user_login'),
    path('profile/', views.UserProfileView.as_view(), name='user_profile'),
    path('doctor/<int:pk>/', views.DoctorProfileView.as_view(), name='doctor_profile'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]
