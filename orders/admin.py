from django.contrib import admin
from .models import Order
from django.core.mail import send_mail
from django.conf import settings

# Admin interface for Order management
class OrderAdmin(admin.ModelAdmin):
    list_display = ('tracking_id', 'sender_name', 'receiver_name', 'status', 'driver', 'created_by', 'created_at')
    list_filter = ('status', 'driver', 'created_by')
    search_fields = ('tracking_id', 'sender_name', 'receiver_name', 'sender_phone', 'receiver_phone')
    readonly_fields = ('tracking_id', 'created_at', 'delivered_at', 'created_by')
    fieldsets = (
        (None, {'fields': ('tracking_id', 'status', 'created_by')}),
        ('Sender Details', {'fields': ('sender_name', 'sender_phone', 'sender_email', 'sender_address')}),
        ('Receiver Details', {'fields': ('receiver_name', 'receiver_phone', 'receiver_email', 'receiver_address')}),
        ('Parcel Details', {'fields': ('parcel_description', 'additional_notes')}),
        ('Pricing & Dates', {'fields': ('price', 'delivery_date', 'created_at', 'delivered_at')}),
        ('Driver Assignment', {'fields': ('driver',)}),
        ('Proof of Delivery', {'fields': ('proof_image',)}),
    )
    
    actions = ['approve_orders', 'reject_orders']
    
    def approve_orders(self, request, queryset):
        for order in queryset:
            if order.status == 'pending_approval':
                order.status = 'pending'
                order.save()
                
                # Send approval notification
                if order.driver:
                    send_mail(
                        'Order Approved',
                        f'Your order (Tracking ID: {order.tracking_id}) has been approved by admin.',
                        settings.DEFAULT_FROM_EMAIL,
                        [order.driver.email],
                        fail_silently=False,
                    )
        
        self.message_user(request, f"{queryset.count()} orders approved successfully.")
    
    approve_orders.short_description = "Approve selected orders"
    
    def reject_orders(self, request, queryset):
        for order in queryset:
            if order.status == 'pending_approval':
                order.status = 'cancelled'
                order.save()
                
                # Send rejection notification
                if order.driver:
                    send_mail(
                        'Order Rejected',
                        f'Your order (Tracking ID: {order.tracking_id}) has been rejected by admin.',
                        settings.DEFAULT_FROM_EMAIL,
                        [order.driver.email],
                        fail_silently=False,
                    )
        
        self.message_user(request, f"{queryset.count()} orders rejected.")

admin.site.register(Order, OrderAdmin)