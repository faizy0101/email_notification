from django.urls import path
from .views import LoginView, NotificationListView

urlpatterns = [
    path('login/', LoginView.as_view(), name='login'),
    path('notifications/', NotificationListView.as_view(), name='notification-list'),
]