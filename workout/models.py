from django.db import models
from django.contrib.auth.models import User

class WorkoutSession(models.Model):
    user = models.ForeignKey(User, verbose_name=("Workout"), on_delete=models.CASCADE, to_field="id", related_name="workout_id")
    date = models.DateField()
    focus_area = models.CharField( max_length=50)
    duration = models.IntegerField()

    class Meta:
        db_table = 'WorkoutSession'
        unique_together = ['user', 'date']
        

class ExerciseLog(models.Model):
    session = models.ForeignKey(WorkoutSession, verbose_name=("Workout"), on_delete=models.CASCADE, to_field="id", related_name="workout_id")
    excersies_name= models.CharField(default="", max_length=50)
    sets = models.IntegerField()
    reps = models.IntegerField()
    weight_lifted = models.IntegerField()

    class Meta:
        db_table = "ExerciseLog"
