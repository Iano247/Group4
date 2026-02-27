
from django.db import models

# Create your models here.
class Student(models.Model):
    image = models.ImageField(upload_to='students/',null=True,blank=True)
    name = models.CharField(max_length=20)
    gender = models.CharField(max_length=25,null=True)
    course = models.CharField(max_length=30)
    age = models.IntegerField()
    email = models.EmailField(null=True)

    def __str__(self):
        return self.name

class Exams(models.Model):
    name = models.CharField(max_length=20)

    def __str__(self):
        return self.name

