from rest_framework import viewsets
from rest_framework.filters import SearchFilter
from django_filters.rest_framework import DjangoFilterBackend
from .models import Product
from .serializers import ProductSerializer


class ProductViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Product.objects.all().prefetch_related('stocks__branch', 'anime', 'category')
    serializer_class = ProductSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]

    filterset_fields = {
        'category__slug': ['exact'],
        'anime__slug': ['exact'],
        'stocks__branch': ['exact'],
        'price': ['gte', 'lte'],
    }
    search_fields = ['name', 'sku', 'anime__title', 'category__name']