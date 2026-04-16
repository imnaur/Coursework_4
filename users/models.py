from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    email = models.EmailField(
        unique=True, verbose_name="Почта", help_text="Введите свою почту"
    )
    phone_number = models.CharField(
        verbose_name="Номер телефона",
        blank=True,
        null=True,
        help_text="Введите номер телефона",
    )
    country = models.CharField(
        verbose_name="Страна",
        blank=True,
        null=True,
        help_text="Введите страну проживания",
    )
    avatar = models.ImageField(
        verbose_name="Аватар",
        blank=True,
        null=True,
        help_text="Добавьте свою фотографию",
    )

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = [
        "username",
    ]

    class Meta:
        permissions = [
            ("can_view_all_users", "Can view all users"),
            ("can_block_user", "Can block a user"),
        ]

    def __str__(self):
        return self.email
