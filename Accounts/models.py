from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Profile(models.Model):
    

    role_choices = [
        ("customer","Customer"),
        ("agent","Agent"),
        ("admin","Admin")
    ]

    user = models.OneToOneField(User,on_delete=models.CASCADE)
    role = models.CharField(max_length=20,choices=role_choices,default="customer")
    avatar = models.ImageField(null=True,blank=True,upload_to="avatars/")


    def __str__(self):
        return self.user.username