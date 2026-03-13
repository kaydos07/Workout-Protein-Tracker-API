from nutrition import views
from django.urls import path

urlpatterns = [
    path('getnutrition/', views.GetNutrition, name='GetNutrition'),
    path('editnutrition/<str:date>/<int:id>/', views.EditNutrition, name='EditNutrition'),
    path('addnutrition/', views.AddNutrition, name='AddNutrition'),
    path('totalnutrition/<str:date>/', views.TotalNutrition, name='AddNutrition'),
]
