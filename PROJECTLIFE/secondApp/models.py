from django.db import models

# Create your models here.
class Lake(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    size = models.FloatField(max_length=100)
    latitude = models.FloatField(max_length=100)
    longitude = models.FloatField(max_length=100)
    isSalty = models.BooleanField(default=False)
    updated_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)


class Ocean(models.Model):
    name = models.CharField(max_length=150)
    description = models.TextField()
    size = models.FloatField()
    latitude = models.FloatField()
    longitude = models.FloatField()
    isSalty = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)