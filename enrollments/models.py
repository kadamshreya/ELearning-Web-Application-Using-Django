from django.db import models


class Course(models.Model):
    title = models.CharField(max_length=200, blank=True, null=True)
    short_desc = models.CharField(max_length=255, blank=True, null=True)  
    full_desc = models.TextField(blank=True, null=True)  
    price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True) 
    industry = models.CharField(max_length=100, blank=True, null=True)  
    expert = models.CharField(max_length=100, blank=True, null=True)  
    duration = models.CharField(max_length=100, blank=True, null=True) 

    def __str__(self):
        return self.title if self.title else "Unnamed Course"


class Enrollment(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    message = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.course.title}"
    
class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True) 

    def __str__(self):
        return f"{self.name} - {self.email}"