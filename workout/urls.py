from workout import views
from django.urls import path
import datetime

urlpatterns = [
    path('addworkout/', views.AddWorkout, name='AddWorkout'),
    path('getworkout/', views.GetWorkout, name='GetWorkout'),
    path('editworkout/', views.EditWorkout, name='EditWorkout'),
    path('addexerciselog/<str:date>/', views.AddExerciseLog, name='AddExerciseLog'),    
    path('editexerciselog/<str:date>/<int:id>/', views.EditExcerciseLog, name='EditExerciseLog'),
    path('getexerciselog/<str:date>/', views.GetExerciseLog, name='GetExerciseLog'),
]