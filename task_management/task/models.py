from django.db import models

# Create your models here.

class TaskModel(models.Model):
    name=models.CharField(max_length=60)
    desc=models.TextField()
    deadline=models.DateTimeField()

class HistoryTaskModel(models.Model):
    name=models.CharField(max_length=60)
    desc=models.TextField()
    deadline=models.DateTimeField()