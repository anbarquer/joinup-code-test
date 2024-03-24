from django.db import models
from django.conf import settings


class Client(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    phone = models.CharField(max_length=15)
    hobbies = models.TextField()
    is_email_validated = models.BooleanField(default=False)
    is_phone_validated = models.BooleanField(default=False)

