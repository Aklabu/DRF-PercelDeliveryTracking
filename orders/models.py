from django.db import models
from accounts.models import CustomUser
import random
import string
from django.utils import timezone

def generate_tracking_id():
    return ''.join(random.choices(string.digits, k=8))

# Order model to manage delivery orders
class Order(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('pending_approval', 'Pending Approval'),  # New status for driver-created orders
        ('assigned', 'Assigned'),
        ('on_the_way', 'On the Way'),
        ('delivered', 'Delivered'),
        ('cancelled', 'Cancelled'),
    ]
    
    CREATED_BY_CHOICES = [
        ('admin', 'Admin'),
        ('driver', 'Driver'),
    ]
    
    tracking_id = models.CharField(max_length=8, unique=True, default=generate_tracking_id)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_by = models.CharField(max_length=10, choices=CREATED_BY_CHOICES, default='admin')  # Track who created the order
    
    # Sender details
    sender_name = models.CharField(max_length=255)
    sender_phone = models.CharField(max_length=20)
    sender_email = models.EmailField()
    sender_address = models.TextField()
    
    # Receiver details
    receiver_name = models.CharField(max_length=255)
    receiver_phone = models.CharField(max_length=20)
    receiver_email = models.EmailField()
    receiver_address = models.TextField()
    
    # Parcel details
    parcel_description = models.TextField()
    additional_notes = models.TextField(blank=True)
    
    # Pricing and dates
    price = models.DecimalField(max_digits=10, decimal_places=2)
    delivery_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    delivered_at = models.DateTimeField(null=True, blank=True)
    
    # Driver assignment
    driver = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True, blank=True)
    
    # Proof of delivery
    proof_image = models.ImageField(upload_to='proof_images/', null=True, blank=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Order #{self.tracking_id} - {self.status}"