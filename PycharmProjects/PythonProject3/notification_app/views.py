from rest_framework import status, generics, permissions
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.authtoken.models import Token
from django.utils import timezone
from datetime import timedelta
from .models import LoginNotification
from .serializers import LoginSerializer
from .tasks import send_login_notification


class LoginView(APIView):
    """
    Login API that returns a token and schedules an email notification
    to be sent 1 hour after successful login.
    """
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        user = serializer.validated_data['user']
        
        # Get or create token
        token, created = Token.objects.get_or_create(user=user)
        
        # Create login notification record
        scheduled_at = timezone.now() + timedelta(hours=1)
        notification = LoginNotification.objects.create(
            user=user,
            email=user.email,
            message=f"Hello {user.username},\n\nYou successfully logged in at {timezone.now().strftime('%Y-%m-%d %H:%M:%S')}.\nThis is a scheduled notification sent 1 hour after your login.",
            scheduled_at=scheduled_at,
        )
        
        # Schedule the email task with 1 hour countdown (3600 seconds)
        send_login_notification.apply_async(args=[notification.id], countdown=3600)
        
        return Response({
            'message': 'Login successful',
            'token': token.key,
            'notification': 'Email scheduled after 1 hour'
        }, status=status.HTTP_200_OK)


class NotificationListView(generics.ListAPIView):
    """
    List login notifications for the authenticated user.
    Users can only view their own notifications.
    """
    serializer_class = None  # Will use a simple serializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        return LoginNotification.objects.filter(user=self.request.user)
    
    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        data = [
            {
                'id': n.id,
                'email': n.email,
                'message': n.message,
                'scheduled_at': n.scheduled_at,
                'is_sent': n.is_sent,
                'created_at': n.created_at,
            }
            for n in queryset
        ]
        return Response(data)