from django.db import models

# Create your models here.
class Employee(models.Model):
    name = models.CharField(max_length= 100)
    email = models.EmailField()
    phone = models.IntegerField()
    address = models.CharField(max_length= 200)
    def __str__(self):
        return self.name