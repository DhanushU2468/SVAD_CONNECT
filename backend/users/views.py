from django.contrib.auth import authenticate
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken

from .models import Doctor, User
from .serializers import (DoctorProfileSerializer,
                          DoctorRegistrationSerializer, UserLoginSerializer,
                          UserProfileSerializer, UserRegistrationSerializer)


class UserRegistrationView(generics.CreateAPIView):
    """
    Register a new patient user.
    """
    queryset = User.objects.all()
    serializer_class = UserRegistrationSerializer
    permission_classes = [permissions.AllowAny]

class DoctorRegistrationView(generics.CreateAPIView):
    """
    Register a new doctor (creates user + doctor profile).
    """
    queryset = Doctor.objects.all()
    serializer_class = DoctorRegistrationSerializer
    permission_classes = [permissions.AllowAny]

class UserLoginView(APIView):
    """
    Login and return JWT tokens.
    """
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = UserLoginSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.validated_data['user']
            refresh = RefreshToken.for_user(user)
            return Response({
                'refresh': str(refresh),
                'access': str(refresh.access_token),
                'user': UserProfileSerializer(user).data
            }, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class UserProfileView(generics.RetrieveUpdateAPIView):
    """
    Retrieve or update user profile.
    """
    serializer_class = UserProfileSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user

class DoctorProfileView(generics.RetrieveAPIView):
    """
    Retrieve doctor profile by ID.
    """
    serializer_class = DoctorProfileSerializer
    permission_classes = [permissions.IsAuthenticated]
    lookup_field = 'user__id'  # Assuming doctor.user.id

    def get_queryset(self):
        return Doctor.objects.all()
