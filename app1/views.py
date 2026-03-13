from django.shortcuts import render,redirect
from  django.utils import timezone
from app2.models import *
from .models import *

def feedback(req):
    seminar = Seminar.objects.order_by('date', 'time').first()

    if req.method == "POST":

        student_name = req.POST.get("student_name")
        student_email = req.POST.get("student_email")

        # check duplicate submission
        already_submitted = Feedback.objects.filter(
            seminar=seminar,
            student_email=student_email
        ).exists()

        if already_submitted:
            return render(req, "APP1/feedback.html", {
                "seminar": seminar,
                "error": "You have already submitted feedback for this seminar."
            })

        Feedback.objects.create(
            seminar=seminar,
            student_name=student_name,
            student_email=student_email,
            q1=req.POST.get("q1"),
            q2=req.POST.get("q2"),
            q3=req.POST.get("q3"),
            q4=req.POST.get("q4"),
            q5=req.POST.get("q5"),
        )

        return render(req, "APP1/feedback.html", {
            "seminar": seminar,
            "success": "Feedback submitted successfully!"
        })

    return render(req, "App1/feedback.html", {"seminar": seminar})