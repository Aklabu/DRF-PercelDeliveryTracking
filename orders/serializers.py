from rest_framework import serializers
from .models import Order
from accounts.serializers import UserProfileSerializer

# Serializer for Order
class OrderSerializer(serializers.ModelSerializer):
    driver = UserProfileSerializer(read_only=True)
    
    class Meta:
        model = Order
        fields = '__all__'
        read_only_fields = ['tracking_id', 'created_at', 'delivered_at', 'status', 'created_by']

class OrderCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = '__all__'
        read_only_fields = ['tracking_id', 'created_at', 'delivered_at', 'status', 'created_by']

class DriverOrderCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = '__all__'
        read_only_fields = ['tracking_id', 'created_at', 'delivered_at', 'status', 'created_by']