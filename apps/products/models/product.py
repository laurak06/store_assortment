from django.db import models
from pytils.translit import slugify
from .category import Category
from .anime import Anime


class Product(models.Model):
    name = models.CharField("Название товара", max_length=255)
    anime = models.ForeignKey(Anime, on_delete=models.CASCADE, related_name='products', verbose_name="Аниме")
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products', verbose_name="Категория")
    sku = models.CharField("Артикул (SKU)", max_length=50, unique=True)
    slug = models.SlugField(unique=True, blank=True)
    price = models.DecimalField("Цена", max_digits=10, decimal_places=2)
    description = models.TextField("Описание", blank=True)
    image = models.ImageField("Фото товара", upload_to='products/%Y/%m/', blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(f"{self.sku}-{self.name}")
        super().save(*args, **kwargs)

    def __str__(self):
        return f"[{self.sku}] {self.name}"

    class Meta:
        verbose_name = "Товар"
        verbose_name_plural = "Товары"


class ProductStock(models.Model):
    product = models.ForeignKey(Product, related_name='stocks', on_delete=models.CASCADE)
    branch = models.ForeignKey('stores.Branch', related_name='stocks', on_delete=models.CASCADE,
                               verbose_name="Филиал")
    quantity = models.PositiveIntegerField("Остаток", default=0)

    class Meta:
        unique_together = ('product', 'branch')
        verbose_name = "Остаток на складе"
        verbose_name_plural = "Остатки"