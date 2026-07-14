from rest_framework import serializers
from django.contrib.auth.models import User

class SignupSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = ['username','password']

        def create(self, validated_data):

            return User.objects.user(
                username=validated_data['username'],
                password=validated_data['password']
            )