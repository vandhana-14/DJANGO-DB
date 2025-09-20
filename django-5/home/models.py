from django.db import models

# Create your models here.
class user (models.Model):
    username = models.CharField(max_length=20)
    password = models.CharField(max_length=20)
    
class products (models.Model):
    product_name = models.CharField(max_length=20)
    product_price = models.IntegerField()    