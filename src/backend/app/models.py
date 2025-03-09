from django.db import models

class Thread(models.Model):
  threadID = models.CharField(max_length=255)