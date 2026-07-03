from django.db import models

from django.contrib.auth.models import User
# Create your models here.


class Publisher(models.Model):
    name = models.CharField(max_length=255,unique=True)
    address = models.CharField(max_length=255,null=True,blank=True)

    def __str__(self):
        return self.name

class CarBrand(models.Model):
    name = models.CharField(max_length=50)
    country = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Car(models.Model):
    model_name = models.CharField(max_length=50)
    price = models.IntegerField()
    color = models.CharField(max_length=50)
    year = models.DateTimeField(auto_now_add=True)
    brand = models.ManyToManyField(CarBrand)
    publisher = models.ForeignKey(Publisher,on_delete=models.CASCADE,null=True,blank=True)

    def __str__(self):
        return self.model_name


class Comment(models.Model):
    text = models.TextField()
    created  = models.DateTimeField(auto_now=True)
    car = models.ForeignKey(Car,on_delete=models.CASCADE,null=True)
    user = models.ForeignKey(User,on_delete=models.SET_NULL,null=True)


    def __str__(self):
        return self.text

