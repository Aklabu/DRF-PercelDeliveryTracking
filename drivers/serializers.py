from rest_framework import serializers
from orders.models import Order
from orders.serializers import OrderSerializer
from .models import DriverActivity

# Serializer for Driver Activity
class DriverActivitySerializer(serializers.ModelSerializer):
    class Meta:
        model = DriverActivity
        fields = '__all__'

class TripStartSerializer(serializers.Serializer):
    order_id = serializers.IntegerField(required=True)

class DeliveryCompleteSerializer(serializers.Serializer):
    order_id = serializers.IntegerField(required=True)
    proof_image = serializers.ImageField(required=True)
    notes = serializers.CharField(required=False, allow_blank=True)