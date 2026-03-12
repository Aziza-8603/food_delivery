from users.models import User
from rest_framework import serializers

class RegisterSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = ["name", "email", "password", "phone", "role"]




    def create(self, validated_data):
        user = User.objects.create(**validated_data)
        user.set_password(validated_data["password"])
        user.save()
        return user  

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = '__all__'   # only safe fields




