from django.db import models
from django.utils import timezone


class Admin(models.Model):
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=255)
    is_active = models.BooleanField(default=True)
    role = models.CharField(max_length=50, default="Admin")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.email

class Seminar(models.Model):
    topic = models.CharField(max_length=200)
    faculty = models.CharField(max_length=100)
    date = models.DateField()
    time = models.TimeField()
    total_students = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    led_by = models.CharField(max_length=100,default='None')
    created_by = models.ForeignKey(
        Admin,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )
    def __str__(self):
        return self.topic



