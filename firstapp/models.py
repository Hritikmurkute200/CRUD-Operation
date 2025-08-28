from django.db import models

# Create your models here.
class Employee(models.Model):
    Ename=models.CharField(max_length=100)
    Elastname=models.CharField(max_length=100)
    Ephoneno=models.IntegerField()
    Eage=models.IntegerField()
    