from django.db import models
from pytils.translit import slugify

class Anime(models.Model):
    title = models.CharField("Название аниме", max_length=255)
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField("Описание", blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Аниме (Тайтл)"
        verbose_name_plural = "Аниме (Тайтлы)"