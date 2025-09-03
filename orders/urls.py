from django.urls import path
from .views import OrderListView, OrderDetailView, OrderCreateView, DriverOrderCreateView, DriverOrderListView, DriverOrderDetailView

urlpatterns = [
    # Admin Order Management
    path('', OrderListView.as_view(), name='order-list'),
    path('create/', OrderCreateView.as_view(), name='order-create'),
    path('<int:pk>/', OrderDetailView.as_view(), name='order-detail'),
    
    # Driver Order Management
    path('driver/create/', DriverOrderCreateView.as_view(), name='driver-order-create'),
    path('driver/orders/', DriverOrderListView.as_view(), name='driver-order-list'),
    path('driver/orders/<int:pk>/', DriverOrderDetailView.as_view(), name='driver-order-detail'),
]