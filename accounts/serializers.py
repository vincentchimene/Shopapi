from rest_framework import serializers

from accounts.models import User, Address


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id','email','phone','first_name','last_name','is_active']

        read_only_fields = ['id','username']

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True,style={'input_type':'password'})

    class Meta:
        model = User
        fields = ['email', 'username', 'phone','first_name','last_name','password']
    def create(self, validated_data):
        return User.objects.create_user(**validated_data)

class AddressSerializer(serializers.ModelSerializer):
    class Meta:
        model = Address
        exclude = ['user']
        read_only_fields = ['id', 'user']