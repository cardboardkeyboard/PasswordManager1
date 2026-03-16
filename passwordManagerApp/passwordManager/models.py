from django.db import models
from django.contrib.auth.models import User

class UserInfo(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    site_name = models.CharField(max_length=200)
    site_username = models.CharField(max_length=200)
    site_password = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)
    twoFA = models.BooleanField(default=False)

class Vault(models.Model):
    name = models.CharField(max_length=200)
    create_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)
    # add icon
    description = models.TextField()

class Credentials(models.Model):
    vault = models.ForeignKey(Vault, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    username = models.CharField(max_length=200)
    password = models.CharField(max_length=200)
    url = models.CharField(max_length=400)
    notes = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)

class AuditLog(models.Model):
    user = models.ForeignKey(UserInfo, on_delete=models.CASCADE)
    credential = models.ForeignKey(Credentials, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    # not sure but should create audit actions somehow
    ip_address = models.GenericIPAddressField()

class UserSessions(models.Model):
    user = models.ForeignKey(UserInfo, on_delete=models.CASCADE)
    token_hash = models.CharField(max_length=200)
    device_name = models.CharField(max_length=200)
    ip_address = models.GenericIPAddressField()
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()
    last_login_at = models.DateTimeField()
    last_active_at = models.DateTimeField()

def __str__(self):
    return f"{self.site_name} ({self.site_username})"

