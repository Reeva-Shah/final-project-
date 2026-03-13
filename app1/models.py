from django.db import models
from app2.models import *



class Feedback(models.Model):

    seminar = models.ForeignKey(Seminar, on_delete=models.CASCADE)

    student_name = models.CharField(max_length=100)
    student_email = models.EmailField()

    q1 = models.CharField(max_length=50)
    q2 = models.CharField(max_length=50)
    q3 = models.CharField(max_length=50)
    q4 = models.CharField(max_length=50)
    q5 = models.CharField(max_length=50)

    class Meta:
        unique_together = ['seminar', 'student_email']

    submitted_at = models.DateTimeField(auto_now_add=True)