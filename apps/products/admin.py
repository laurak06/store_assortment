from django.contrib import admin
from .models import Category, Anime, Product, ProductStock


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    pass


@admin.register(Anime)
class AnimeAdmin(admin.ModelAdmin):
    pass


class StockInline(admin.TabularInline):
    model = ProductStock
    extra = 0

    def get_readonly_fields(self, request, obj=None):
        # Консультант видит филиал и товар, но не может менять их (только кол-во)
        if request.user.groups.filter(name="Консультанты").exists():
            return ['product', 'branch']
        return []

    def has_add_permission(self, request, obj):
        # Консультант не может добавлять новые строки (филиалы) к товару
        if request.user.groups.filter(name="Консультанты").exists():
            return False
        return True


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('sku', 'name', 'anime', 'price')
    list_filter = ('anime', 'category')
    search_fields = ('name', 'sku')
    inlines = [StockInline]

    def get_readonly_fields(self, request, obj=None):
        # Консультант вообще не может менять описание товара
        if request.user.groups.filter(name="Консультанты").exists():
            return [f.name for f in self.model._meta.fields]
        return super().get_readonly_fields(request, obj)


@admin.register(ProductStock)
class ProductStockAdmin(admin.ModelAdmin):
    list_display = ('product', 'branch', 'quantity')
    list_filter = ('branch',)

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        # Если это консультант с привязанным филиалом — показываем только его филиал
        if request.user.groups.filter(name="Консультанты").exists() and request.user.branch:
            return qs.filter(branch=request.user.branch)
        return qs