from django.db import models
from orders.models import Order
from accounts.models import CustomUser

# Driver model to manage delivery drivers
class DriverActivity(models.Model):
    driver = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    activity_type = models.CharField(max_length=50)  # 'trip_start', 'delivery_complete'
    timestamp = models.DateTimeField(auto_now_add=True)
    notes = models.TextField(blank=True)
    
    class Meta:
        ordering = ['-timestamp']