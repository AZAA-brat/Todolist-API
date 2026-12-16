from rest_framework import serializers
from django.contrib.auth import get_user_model, authenticate
from django.contrib.auth import password_validation
from rest_framework.validators import UniqueValidator

User = get_user_model()

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    email = serializers.EmailField(
        validators=[UniqueValidator(queryset=User.objects.all())]
    )
    class Meta:
        model = User
        fields = ["username", "email", "password"]

    def validate_password(self, value):
        password_validation.validate_password(value, user=None)
        return value

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)

class LoginSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=150)
    password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        user = authenticate(
            self.context.get("request"),
            username = attrs["username"],
            password = attrs["password"],
        )
        if user is None:
            raise serializers.ValidationError("invalid credentials")
        attrs["user"] = user
        return attrs

class MeSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "email"]

class TokenResponseSerializer(serializers.Serializer):
    token = serializers.CharField()