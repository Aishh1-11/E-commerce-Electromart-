from django.db import models

# Create your models here.

class CategoryDb(models.Model):

    Category_name = models.CharField(max_length=100,null=True,blank=True)
    Description = models.CharField(max_length=100, null=True, blank=True)
    Image = models.ImageField(upload_to="category images", null=True, blank=True)

class ProductDb(models.Model):

    CategoryName = models.CharField(max_length=100,null=True,blank=True)
    Product_name = models.CharField(max_length=100,null=True,blank=True)
    Price = models.IntegerField(null=True,blank=True)
    Brand = models.CharField(max_length=100,null=True,blank=True)
    Short_description = models.TextField(max_length=300,null=True,blank=True)
    Detailed_description = models.TextField(max_length=600,null=True,blank=True)
    Image1 = models.ImageField(upload_to='product images',null=True,blank=True)
    Image2 = models.ImageField(upload_to='product images',null=True,blank=True)
    Image3 = models.ImageField(upload_to='product images',null=True,blank=True)

