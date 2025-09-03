from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import TrackingSerializer
from orders.models import Order
from .models import TrackingLog
from django.shortcuts import get_object_or_404
from django.utils import timezone
from user_agents import parse
from orders.serializers import OrderSerializer

# Tracking View to handle order tracking requests
class TrackingView(APIView):
    def get(self, request):
        serializer = TrackingSerializer(data=request.query_params)
        if serializer.is_valid():
            tracking_id = serializer.validated_data['tracking_id']
            order = get_object_or_404(Order, tracking_id=tracking_id)
            
            # Check if delivery is complete and link expired
            if order.status == 'delivered' and (timezone.now() - order.delivered_at).days > 3:
                return Response(
                    {"error": "This tracking link has expired."},
                    status=status.HTTP_410_GONE
                )
            
            # Log the tracking request
            user_agent = parse(request.META.get('HTTP_USER_AGENT', ''))
            TrackingLog.objects.create(
                order=order,
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=str(user_agent)
            )
            
            return Response(OrderSerializer(order).data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)