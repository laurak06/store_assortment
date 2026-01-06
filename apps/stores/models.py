from django.db import models
from pytils.translit import slugify


class Branch(models.Model):
    name = models.CharField("Название филиала", max_length=100)
    slug = models.SlugField("Ссылка (slug)", unique=True, blank=True)
    city = models.CharField("Город", max_length=100)
    address = models.CharField("Адрес", max_length=255)
    phone = models.CharField("Телефон", max_length=20, blank=True)
    working_hours = models.CharField("Часы работы", max_length=100, help_text="Например: Пн-Вс 10:00-22:00")
    description = models.TextField("Описание / Как добраться", blank=True)
    map_link = models.URLField("Ссылка на карту", blank=True, help_text="Ссылка на 2GIS")

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(f"{self.city}-{self.name}")
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.city} - {self.name}"

    class Meta:
        verbose_name = "Филиал"
        verbose_name_plural = "Филиалы"