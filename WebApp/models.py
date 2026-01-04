from django.db import models

# Create your models here.
class UserDb(models.Model):

 Username = models.CharField(max_length=40,null=True,blank=True)
 Password = models.CharField(max_length=40,null=True,blank=True)
 Confirm_password = models.CharField(max_length=40,null=True,blank=True)
 Email = models.EmailField(max_length=40,null=True,blank=True)


class ContactDb(models.Model):

    Name = models.CharField(max_length=100)
    Email = models.EmailField(max_length=100)
    Phone = models.IntegerField()
    Subject = models.CharField(max_length=200)
    Message = models.TextField(max_length=500)