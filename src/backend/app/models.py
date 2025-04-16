from django.db import models

class Thread(models.Model):
  threadID = models.CharField(max_length=255)

class User(models.Model):
  username = models.CharField(max_length=20, primary_key=True)
  password = models.CharField(max_length=20)

class Annotation(models.Model):
  user = models.ForeignKey(User, on_delete=models.CASCADE)