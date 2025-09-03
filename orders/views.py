from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions

from accounts.models import CustomUser
from .models import Order
from .serializers import OrderSerializer, OrderCreateSerializer, DriverOrderCreateSerializer
from django.shortcuts import get_object_or_404
from django.core.mail import send_mail
from django.conf import settings

# Order List and Detail Views
class OrderListView(APIView):
    permission_classes = [permissions.IsAdminUser]
    
    def get(self, request):
        orders = Order.objects.all().order_by('-created_at')
        serializer = OrderSerializer(orders, many=True)
        return Response(serializer.data)

class OrderDetailView(APIView):
    permission_classes = [permissions.IsAdminUser]
    
    def get(self, request, pk):
        order = get_object_or_404(Order, pk=pk)
        serializer = OrderSerializer(order)
        return Response(serializer.data)

# Order Create View for Admin
class OrderCreateView(APIView):
    permission_classes = [permissions.IsAdminUser]
    
    def post(self, request):
        serializer = OrderCreateSerializer(data=request.data)
        if serializer.is_valid():
            order = serializer.save(created_by='admin')
            
            # Send emails if driver is assigned
            if order.driver:
                # Email to driver
                send_mail(
                    'New Delivery Assignment',
                    f'You have been assigned a new delivery (Tracking ID: {order.tracking_id})',
                    settings.DEFAULT_FROM_EMAIL,
                    [order.driver.email],
                    fail_silently=False,
                )
                
                # Email to sender and receiver
                send_mail(
                    'Your Order Details',
                    f'Your order has been created. Tracking ID: {order.tracking_id}',
                    settings.DEFAULT_FROM_EMAIL,
                    [order.sender_email, order.receiver_email],
                    fail_silently=False,
                )
            
            return Response(OrderSerializer(order).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# Order Create View for Drivers
class DriverOrderCreateView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    
    def post(self, request):
        # Check if user is a driver
        if not request.user.is_driver:  # Assuming you have an is_driver field in your CustomUser model
            return Response(
                {'error': 'Only drivers can create orders'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        serializer = DriverOrderCreateSerializer(data=request.data)
        if serializer.is_valid():
            # Set the driver as the current user and status as pending_approval
            order = serializer.save(
                driver=request.user,
                status='pending_approval',
                created_by='driver'
            )
            
            # Send notification to admin
            admin_users = CustomUser.objects.filter(is_staff=True)
            admin_emails = [admin.email for admin in admin_users if admin.email]
            
            if admin_emails:
                send_mail(
                    'New Order Requires Approval',
                    f'A new order (Tracking ID: {order.tracking_id}) has been created by driver {request.user.email} and requires approval.',
                    settings.DEFAULT_FROM_EMAIL,
                    admin_emails,
                    fail_silently=False,
                )
            
            # Notify the driver
            send_mail(
                'Order Submitted for Approval',
                f'Your order (Tracking ID: {order.tracking_id}) has been submitted and is waiting for admin approval.',
                settings.DEFAULT_FROM_EMAIL,
                [request.user.email],
                fail_silently=False,
            )
            
            return Response(OrderSerializer(order).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# View for drivers to see their own orders
class DriverOrderListView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    
    def get(self, request):
        if not request.user.is_driver:
            return Response(
                {'error': 'Only drivers can access this endpoint'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        orders = Order.objects.filter(driver=request.user).order_by('-created_at')
        serializer = OrderSerializer(orders, many=True)
        return Response(serializer.data)
    

# I Add this line on 6.27am - 21/08/25
# Driver Order Detail View
class DriverOrderDetailView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    
    def get(self, request, pk):
        # Safe check for is_driver field
        # is_driver = getattr(request.user, 'is_driver', False)
        is_driver = request.user.groups.filter(name='Drivers').exists()
        if not is_driver:
            return Response(
                {'error': 'Only drivers can access this endpoint'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        # Get the order, but only if it belongs to the current driver
        order = get_object_or_404(Order, pk=pk, driver=request.user)
        serializer = OrderSerializer(order)
        return Response(serializer.data)