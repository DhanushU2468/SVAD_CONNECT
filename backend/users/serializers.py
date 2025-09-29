from django.contrib.auth import authenticate
from rest_framework import serializers

from .models import Doctor, User


class UserRegistrationSerializer(serializers.ModelSerializer):
    """
    Serializer for user registration.
    """
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ('username', 'email', 'password', 'location', 'is_patient')
        extra_kwargs = {
            'password': {'write_only': True},
        }

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password'],
            location=validated_data.get('location', ''),
            is_patient=validated_data.get('is_patient', True)
        )
        return user

class DoctorRegistrationSerializer(serializers.ModelSerializer):
    """
    Serializer for doctor registration (extends user).
    """
    user = UserRegistrationSerializer()

    class Meta:
        model = Doctor
        fields = ('user', 'specialty', 'location', 'is_online', 'rating')

    def create(self, validated_data):
        user_data = validated_data.pop('user')
        user = User.objects.create_user(
            username=user_data['username'],
            email=user_data['email'],
            password=user_data['password'],
            location=user_data.get('location', ''),
            is_patient=False  # Doctors are not patients
        )
        doctor = Doctor.objects.create(user=user, **validated_data)
        return doctor

class UserLoginSerializer(serializers.Serializer):
    """
    Serializer for user login.
    """
    username = serializers.CharField()
    password = serializers.CharField()

    def validate(self, attrs):
        username = attrs.get('username')
        password = attrs.get('password')

        if username and password:
            user = authenticate(username=username, password=password)
            if not user:
                raise serializers.ValidationError('Invalid credentials')
            if not user.is_active:
                raise serializers.ValidationError('User account is disabled')
            attrs['user'] = user
            return attrs
        else:
            raise serializers.ValidationError('Must include username and password')

class UserProfileSerializer(serializers.ModelSerializer):
    """
    Serializer for user profile retrieval/update.
    """
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'location', 'is_patient', 'date_joined')

class DoctorProfileSerializer(serializers.ModelSerializer):
    """
    Serializer for doctor profile.
    """
    user = UserProfileSerializer(read_only=True)

    class Meta:
        model = Doctor
        fields = ('id', 'user', 'specialty', 'location', 'is_online', 'rating')
