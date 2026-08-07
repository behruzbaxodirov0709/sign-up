from django.db import models

from django.contrib.auth.models import AbstractBaseUser, AbstractUser, User   

class ModelUser(AbstractUser):
    address = models.CharField(max_length=100, null=True, blank=True)
    phone_number = models.CharField(max_length=12, null=True, blank=True)

    