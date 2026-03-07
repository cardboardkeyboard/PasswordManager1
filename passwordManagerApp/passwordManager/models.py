from django.db import models
from django.contrib.auth.models import User

class Information(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    site_name = models.CharField(max_length=200)
    site_username = models.CharField(max_length=200)
    site_password = models.CharField(max_length=200)

def __str__(self):
    return f"{self.site_name} ({self.site_username})"

