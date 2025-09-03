from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

# CustomUser Admin Configuration
class CustomUserAdmin(UserAdmin):
    list_display = ('email', 'full_name', 'is_approved', 'is_staff')
    list_filter = ('is_approved', 'is_staff', 'is_superuser')
    search_fields = ('email', 'full_name', 'phone_no')
    ordering = ('email',)
    
    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Personal Info', {'fields': (
            'full_name', 'birth_date', 'gender', 'address', 
            'phone_no', 'national_id', 'license_number', 
            'vehicle_number', 'additional_info', 'profile_pic'
        )}),
        ('Permissions', {'fields': ('is_approved', 'is_active', 'is_staff', 'is_superuser')}),
        ('Important dates', {'fields': ('last_login', 'date_joined')}),
    )
    
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'password1', 'password2'),
        }),
    )

admin.site.register(CustomUser, CustomUserAdmin)