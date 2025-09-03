from django.urls import path
from .views import TrackingView

urlpatterns = [
    path('', TrackingView.as_view(), name='track-order'),
]