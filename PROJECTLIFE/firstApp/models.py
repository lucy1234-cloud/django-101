from django.db import models

# Create your models here.
class student(models.Model):
    name = models.CharField(max_length=200)
    dob = models.DateField()
    age = models.IntegerField()
    course = models.CharField(max_length=200)
    height = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class Hobby(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)