from rest_framework import serializers
from .models import Branch

class BranchListSerializer(serializers.ModelSerializer):
    """Для списка филиалов (кратко)"""
    class Meta:
        model = Branch
        fields = ['id', 'name', 'city', 'address', 'slug']

class BranchDetailSerializer(serializers.ModelSerializer):
    """Полная информация о филиале"""
    class Meta:
        model = Branch
        fields = [
            'id', 'name', 'city', 'address', 'slug',
            'phone', 'working_hours', 'description', 'map_link'
        ]