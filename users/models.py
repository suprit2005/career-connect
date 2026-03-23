from django.db import models
from django.contrib.auth.models import User

class Users(models.Model):
    username=models.CharField(max_length=100)
    email=models.EmailField()
    password1=models.CharField(max_length=200)
    password2=models.CharField(max_length=200)

    def __str__(self):
        return self.fullname



class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    is_company = models.BooleanField(default=False)

    def __str__(self):
        return self.user.username


from django.db.models.signals import post_save
from django.dispatch import receiver

@receiver(post_save, sender=User)
def create_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)