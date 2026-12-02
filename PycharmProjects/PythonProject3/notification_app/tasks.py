import logging
from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings
from .models import LoginNotification

logger = logging.getLogger(__name__)


@shared_task(bind=True, max_retries=3, default_retry_delay=60)
def send_login_notification(self, notification_id):
  
    #Retries up to 3 times with 60 second delay between retries.

    try:
        notification = LoginNotification.objects.get(id=notification_id)
    except LoginNotification.DoesNotExist:
        logger.error(f"LoginNotification {notification_id} not found")
        return f"Notification {notification_id} not found"

    # no duplicate sending
    if notification.is_sent:
        logger.info(f"Notification {notification_id} already sent, skipping")
        return f"Notification {notification_id} already sent"

    try:
        send_mail(
            subject='Login Notification',
            message=notification.message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[notification.email],
            fail_silently=False,
        )
        
        
        notification.is_sent = True
        notification.save(update_fields=['is_sent'])
        
        logger.info(f"Login notification sent successfully for user {notification.user.username}")
        return f"Email sent to {notification.email}"
        
    except Exception as exc:
        logger.error(f"Failed to send notification {notification_id}: {exc}")
        # Retry the task
        raise self.retry(exc=exc)