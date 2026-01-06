from rest_framework import serializers
from .models import Product, ProductStock


class StockSerializer(serializers.ModelSerializer):
    branch_name = serializers.CharField(source='branch.name', read_only=True)
    branch_city = serializers.CharField(source='branch.city', read_only=True)

    class Meta:
        model = ProductStock
        fields = ['branch_name', 'branch_city', 'quantity']

class ProductSerializer(serializers.ModelSerializer):
    anime_title = serializers.CharField(source='anime.title', read_only=True)
    category_name = serializers.CharField(source='category.name', read_only=True)
    # Показываем остатки внутри товара
    availability = StockSerializer(source='stocks', many=True, read_only=True)

    class Meta:
        model = Product
        fields = [
            'id', 'sku', 'name', 'slug', 'price',
            'anime_title', 'category_name',
            'description', 'availability'
        ]