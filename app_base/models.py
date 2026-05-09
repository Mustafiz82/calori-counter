from django.db import models
from django.contrib.auth.models import User

# Name, Age, Gender, Height, Weight bmr total_consumed_today
class ProfileModel(models.Model):
    user = models.OneToOneField(User, related_name='profile', on_delete=models.CASCADE, null=True)

    GENDER = [
        ('Male', 'Male'), 
        ('Female', 'Female'),
    ]
    name = models.CharField(max_length=255, null=True)
    age = models.IntegerField(null=True)
    gender = models.CharField(choices= GENDER, max_length=50, null=True)
    height = models.FloatField(null=True)
    weight = models.FloatField(null=True)
    bmr = models.FloatField(null=True)
    total_consumed_today = models.FloatField(null=True)

    def __str__(self):
        return self.name
    
# (Item name, Calorie consumed)
class TrackCalorieModel(models.Model):
    user = models.ForeignKey(User, related_name='track_calorie', on_delete=models.CASCADE, null=True)

    item_name = models.CharField(max_length=255, null=True)
    calorie_consumed = models.FloatField(null=True)
    total_consumed_today = models.FloatField(default=0.0, null=True)
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.item_name


