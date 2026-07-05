from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class CustomUser(AbstractUser):
    phone_number=models.CharField(max_length=10,blank=True,null=True)
    address=models.CharField(max_length=200,blank=True,null=True)
    email=models.EmailField(unique=True)
    USERNAME_FIELD='email'
    REQUIRED_FIELDS=['username']
    
    
    
    def __str__(self):
        return self.email

class Profile(models.Model):
    STATUS_CHOICE=[
        ('he/him','HE/HIM'),
        ('she/her','SHE/HER')
    ]
    
    user=models.OneToOneField(CustomUser,on_delete=models.CASCADE)
    bio=models.TextField(max_length=100,null=True,blank=True)
    age=models.IntegerField(null=True,blank=True)
    profile_pic=models.ImageField(
        upload_to='images/user_profile_pic',
        null=True,
        blank=True
    )
    single_status=models.BooleanField(
        default=False
       
        
        
    )
    pronunce=models.CharField(
        max_length=10,
        choices=STATUS_CHOICE,
        null=True,
        blank=True
        )
    
    
    def __str__(self):
        return self.user.username