from django.db import models
from django.db.models import CASCADE

from config import settings

STATUS_CHOICES_NEWSLETTER = [
    ("created", "Создана"),
    ("started", "Запущена"),
    ("completed", "Завершена"),
]
STATUS_CHOICES_ATTEMPT = [("successful", "Успешно"), ("unsuccessful", "Не успешно")]


class Subscriber(models.Model):
    email = models.EmailField(unique=True, verbose_name="Почта")
    name = models.CharField(max_length=100, verbose_name="ФИО")
    comment = models.TextField(verbose_name="Комментарий")
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        verbose_name="Владелец",
        blank=True,
        null=True,
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Подписчик"
        verbose_name_plural = "Подписчики"
        permissions = [
            ("can_view_all_subscribers", "Can view all subscribers"),
        ]


class Message(models.Model):
    subject = models.CharField(max_length=100, verbose_name="Тема письма")
    body = models.TextField(verbose_name="Тело письма")
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        verbose_name="Владелец",
        blank=True,
        null=True,
    )

    def __str__(self):
        return self.subject

    class Meta:
        verbose_name = "Сообщение"
        verbose_name_plural = "Сообщения"
        permissions = [
            ("can_view_all_messages", "Can view all messages"),
        ]


class Newsletter(models.Model):
    start_date = models.DateTimeField(verbose_name="Дата и время первой отправки ")
    end_date = models.DateTimeField(verbose_name="Дата и время окончания отправки")
    status = models.CharField(verbose_name="Статус", choices=STATUS_CHOICES_NEWSLETTER)
    message = models.ForeignKey(
        Message, on_delete=models.CASCADE, verbose_name="Сообщение"
    )
    recipients = models.ManyToManyField(Subscriber, verbose_name="Получатели рассылки")
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        verbose_name="Владелец",
        blank=True,
        null=True,
    )

    def __str__(self):
        return f"Рассылка {self.message} - со статусом '{self.status}'"

    class Meta:
        verbose_name = "Рассылка"
        verbose_name_plural = "Рассылки"
        permissions = [
            ("can_view_all_newsletters", "Can view any newsletter"),
            ("can_disable_newsletter", "Can disable newsletter"),
        ]


class Attempt(models.Model):
    date = models.DateTimeField(auto_now_add=True, verbose_name="Дата и время попытки")
    status = models.CharField(verbose_name="Статус", choices=STATUS_CHOICES_ATTEMPT)
    mail_response = models.TextField(verbose_name="Ответ почтового сервера")
    newsletter = models.ForeignKey(
        Newsletter, on_delete=CASCADE, verbose_name="Рассылка"
    )

    def __str__(self):
        return f"Попытка от {self.date} - со статусом '{self.status}'"

    class Meta:
        verbose_name = "Попытка рассылки"
        verbose_name_plural = "Попытки рассылок"
