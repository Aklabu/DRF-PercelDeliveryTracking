from django.db import models
from orders.models import Order
from django.utils import timezone

# Tracking Log model to record order tracking events
class TrackingLog(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    ip_address = models.GenericIPAddressField()
    user_agent = models.TextField(blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-timestamp']