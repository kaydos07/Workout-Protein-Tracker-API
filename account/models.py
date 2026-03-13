from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, primary_key=True, to_field="id", related_name="profile")
    Name = models.CharField(max_length=50)
    Age = models.IntegerField() 
    Weight = models.IntegerField()
    Heigh = models.IntegerField()
    Activity_level = models.IntegerField()

    class Meta:
        db_table = 'Profile'