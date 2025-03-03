from django.db import models

class Assistant(models.Model):
  assistantID = models.CharField(max_length=255)
  vectorID = models.CharField(max_length=255)

class Thread(models.Model):
  threadID = models.CharField(max_length=255)