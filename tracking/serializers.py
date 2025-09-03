from rest_framework import serializers
from orders.models import Order
from orders.serializers import OrderSerializer

# Serializer for Tracking
class TrackingSerializer(serializers.Serializer):
    tracking_id = serializers.CharField(max_length=8)