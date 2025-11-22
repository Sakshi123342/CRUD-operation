from django.db import models
#object relation mapping(orm)
# Create your models here.
class Course(models.Model):
    course_name=models.CharField(max_length=50)
    course_duration=models.CharField(max_length=50)
    course_fees=models.DecimalField(max_digits=10,decimal_places=2)

class Enquiry(models.Model):
    name=models.CharField(max_length=50)
    email=models.CharField(max_length=100,unique=True)
    phone=models.IntegerField(unique=True)
    Course=models.CharField(max_length=50)
    datetime=models.DateTimeField(auto_created=True)

    
