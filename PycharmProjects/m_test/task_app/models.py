from django.contrib.auth.models import User, AbstractUser
from django.db import models

# Create your models here.
class User(AbstractUser):
    email = models.EmailField(unique=True)
    name = models.CharField(max_length=100)
    password = models.CharField(max_length=100)


class task(models.Model):
    title=models.CharField(max_length=100)
    description = models.TextField()
    completed=models.BooleanField(default=False)

