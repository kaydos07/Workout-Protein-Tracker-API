from rest_framework import serializers
from .models import NutritionDaily

class NutritionSerializer(serializers.ModelSerializer):
    class Meta:
        model = NutritionDaily
        fields = '__all__'