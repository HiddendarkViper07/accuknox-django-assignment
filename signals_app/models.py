from django.db import models
from django.db.models.signals import pre_save, post_save
from django.dispatch import receiver
from django.db import transaction
import time
import threading

# Simple model for testing
class TestModel(models.Model):
    name = models.CharField(max_length=100)
    
    def __str__(self):
        return self.name