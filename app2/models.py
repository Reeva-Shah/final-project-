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

    def __str__(self):
        return self.topic

class Question(models.Model):
    seminar = models.ForeignKey(Seminar, on_delete=models.CASCADE)
    question_text = models.TextField()

    def __str__(self):
        return self.question_text

class Feedback(models.Model):
    seminar = models.ForeignKey(Seminar, on_delete=models.CASCADE)
    name = models.CharField(max_length=100 ,default="unknown")
    email=models.EmailField()
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    answer = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)

