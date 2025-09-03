from django.urls import path
from .views import (
    UserRegistrationView, UserLoginView, UserLogoutView,
    UserProfileView, ChangePasswordView, ForgotPasswordView,
    VerifyOTPView
)

urlpatterns = [
    # Authentication
    path('register/', UserRegistrationView.as_view(), name='register'),
    path('login/', UserLoginView.as_view(), name='login'),
    path('logout/', UserLogoutView.as_view(), name='logout'),
    
    # Password Management
    path('password/change/', ChangePasswordView.as_view(), name='change-password'),
    path('password/forgot/', ForgotPasswordView.as_view(), name='forgot-password'),
    path('password/reset/', VerifyOTPView.as_view(), name='reset-password'),
    
    # Profile
    path('profile/', UserProfileView.as_view(), name='profile'),
]