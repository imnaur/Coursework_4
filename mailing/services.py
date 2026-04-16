from django.conf import settings
from django.core.mail import send_mail

from mailing.models import Attempt


def send_newsletter(newsletter):
    """Функция для отправки и записи попытки рассылки"""
    recipients = [subscriber.email for subscriber in newsletter.recipients.all()]

    try:
        send_mail(
            subject=newsletter.message.subject,
            message=newsletter.message.body,
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=recipients,
            fail_silently=False,
        )
        status = "successful"
        response = "250 OK: Письма отправлены успешно"

    except Exception as e:
        status = "unsuccessful"
        response = f"Ошибка: {str(e)}"

    Attempt.objects.create(status=status, mail_response=response, newsletter=newsletter)
