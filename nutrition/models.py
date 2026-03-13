from turtle import mode

from django.db import models
from django.contrib.auth.models import User

class NutritionDaily(models.Model):
    user = models.ForeignKey(User, verbose_name=("Nutrition"), on_delete=models.CASCADE, to_field="id", related_name="nutrition_id")
    Date = models.DateField()
    Food = models.CharField(max_length=50)
    Calories = models.IntegerField()
    Proteins = models.IntegerField()

    class Meta:
        db_table = "NutritionDaily"


