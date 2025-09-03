from django.urls import path
from .views import (
    CurrentOrdersView, TripStartView,
    DeliveryCompleteView, ShipmentHistoryView,
    CurrentOrderDetailView, HistoryOrderDetailView  # Add these imports
)

urlpatterns = [
    # Order Management
    path('orders/current/', CurrentOrdersView.as_view(), name='current-orders'),
    path('orders/current/<int:order_id>/', CurrentOrderDetailView.as_view(), name='current-order-detail'),  # New
    path('orders/start/', TripStartView.as_view(), name='trip-start'),
    path('orders/complete/', DeliveryCompleteView.as_view(), name='delivery-complete'),
    path('orders/history/', ShipmentHistoryView.as_view(), name='shipment-history'),
    path('orders/history/<int:order_id>/', HistoryOrderDetailView.as_view(), name='history-order-detail'),  # New
]