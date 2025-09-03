from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from orders.models import Order
from .serializers import (
    OrderSerializer, TripStartSerializer, 
    DeliveryCompleteSerializer, DriverActivitySerializer
)
from .models import DriverActivity
from django.shortcuts import get_object_or_404
from django.utils import timezone

# Current Orders View
class CurrentOrdersView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    
    def get(self, request):
        orders = Order.objects.filter(
            driver=request.user,
            status__in=['assigned', 'on_the_way']
        ).order_by('-created_at')
        serializer = OrderSerializer(orders, many=True)
        return Response(serializer.data)

# Current Order Detail View
class CurrentOrderDetailView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    
    def get(self, request, order_id):
        order = get_object_or_404(
            Order,
            id=order_id,
            driver=request.user,
            status__in=['assigned', 'on_the_way']  # Only current orders
        )
        serializer = OrderSerializer(order)
        return Response(serializer.data)

# Trip Start and Delivery Complete Views
class TripStartView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    
    def patch(self, request):
        serializer = TripStartSerializer(data=request.data)
        if serializer.is_valid():
            order = get_object_or_404(
                Order, 
                id=serializer.validated_data['order_id'],
                driver=request.user
            )
            if order.status == 'assigned':
                order.status = 'on_the_way'
                order.save()
                
                # Record activity
                DriverActivity.objects.create(
                    driver=request.user,
                    order=order,
                    activity_type='trip_start',
                    notes='Driver started the trip'
                )
                
                return Response(
                    {"message": "Trip started successfully."},
                    status=status.HTTP_200_OK
                )
            return Response(
                {"error": "Order is not in the correct state to start trip."},
                status=status.HTTP_400_BAD_REQUEST
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class DeliveryCompleteView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    
    def patch(self, request):
        serializer = DeliveryCompleteSerializer(data=request.data)
        if serializer.is_valid():
            order = get_object_or_404(
                Order, 
                id=serializer.validated_data['order_id'],
                driver=request.user
            )
            if order.status == 'on_the_way':
                order.status = 'delivered'
                order.proof_image = serializer.validated_data['proof_image']
                order.delivered_at = timezone.now()
                order.save()
                
                # Record activity
                DriverActivity.objects.create(
                    driver=request.user,
                    order=order,
                    activity_type='delivery_complete',
                    notes=serializer.validated_data.get('notes', '')
                )
                
                # TODO: Send email notification to customer
                
                return Response(
                    {"message": "Delivery marked as complete."},
                    status=status.HTTP_200_OK
                )
            return Response(
                {"error": "Order is not in the correct state to complete delivery."},
                status=status.HTTP_400_BAD_REQUEST
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# Shipment History View
class ShipmentHistoryView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    
    def get(self, request):
        orders = Order.objects.filter(
            driver=request.user,
            status='delivered'
        ).order_by('-delivered_at')
        serializer = OrderSerializer(orders, many=True)
        return Response(serializer.data)

# History Order Detail View
class HistoryOrderDetailView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    
    def get(self, request, order_id):
        order = get_object_or_404(
            Order,
            id=order_id,
            driver=request.user,
            status='delivered'  # Only delivered orders
        )
        serializer = OrderSerializer(order)
        return Response(serializer.data)