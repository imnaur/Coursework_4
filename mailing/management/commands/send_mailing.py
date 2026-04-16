from django.core.management import BaseCommand

from mailing.models import Newsletter
from mailing.services import send_newsletter


class Command(BaseCommand):
    help = "Запуск рассылок вручную через терминал"

    def handle(self, *args, **options):
        newsletters = Newsletter.objects.filter(status="started")

        if not newsletters:
            self.stdout.write("Нет активных рассылок для отправки.")
            return

        for newsletter in newsletters:
            self.stdout.write(f"Отправка: {newsletter.message.subject}...")
            send_newsletter(newsletter)

        self.stdout.write(self.style.SUCCESS("Все рассылки обработаны!"))
