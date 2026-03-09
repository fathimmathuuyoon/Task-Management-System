from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.
class Login(AbstractUser):
    is_user = models.BooleanField(default= False)

class Task(models.Model):
    user = models.ForeignKey(Login,on_delete=models.CASCADE,related_name='user')
    title= models.CharField(max_length=20)
    description= models.TextField()
    completed= models.BooleanField(default=False)
