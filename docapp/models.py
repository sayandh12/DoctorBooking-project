from django.db import models
from django.contrib.auth.models import User
# Create your models here.


class Profile(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE)
    bio = models.TextField()
    email = models.EmailField()
    address = models.TextField()
    phone_no = models.IntegerField(null=True)

    def __str__(self):
        return self.user.username
    

class Booking(models.Model):
    status = (
        ('pending','pending'),
        ('approved','approved'),
        ('rejected','rejected'),
    )
    user = models.ForeignKey(User,on_delete=models.CASCADE,related_name='user')
    reason = models.TextField()
    bookingdate = models.DateField(blank=True,null=True)
    bookingstatus = models.CharField(choices=status,default='pending')
    doctor = models.ForeignKey(User,on_delete=models.CASCADE,related_name='doctor')