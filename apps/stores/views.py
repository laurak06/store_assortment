from rest_framework import viewsets
from .models import Branch
from .serializers import BranchListSerializer, BranchDetailSerializer

class BranchViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API для просмотра филиалов.
    GET /api/stores/ -> Список всех магазинов
    GET /api/stores/{slug}/ -> Детальная инфа о конкретном магазине
    """
    queryset = Branch.objects.all()
    lookup_field = 'slug'

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return BranchDetailSerializer
        return BranchListSerializer