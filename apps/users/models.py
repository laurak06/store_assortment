from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    branch = models.ForeignKey(
        'stores.Branch',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="Филиал (для сотрудников)",
        related_name='employees'
    )

    class Meta:
        verbose_name = "Пользователь"
        verbose_name_plural = "Пользователи"