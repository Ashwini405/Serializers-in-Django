from django.db import models

# Create your models here.
class Employee(models.Model):
    emp_id=models.IntegerField(primary_key=True)
    emp_name=models.CharField(max_length=30)
    emp_mail=models.EmailField(default="asd@gmail.com")