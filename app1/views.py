from django.shortcuts import render, redirect
from django.contrib import messages
from app1.models import Feedback
from app2.models import Seminar
from django.shortcuts import get_object_or_404

def root_redirect(request):
    # Redirect root to the latest seminar feedback form
    latest_seminar = Seminar.objects.order_by('-date').first()
    if latest_seminar:
        return redirect('feedback', seminar_id=latest_seminar.id)
    else:
        return redirect('dashboard')  # fallback if no seminars exist


def feedback(request, seminar_id):
    seminar = Seminar.objects.get(id=seminar_id)

    if request.method == "POST":
        student_email = request.POST.get("student_email")

        # 1️⃣ Check feedback limit
        if Feedback.objects.filter(seminar=seminar).count() >= seminar.total_students:
            return render(request, "app1/feedback.html", {
                "seminar": seminar,
                "error": "Feedback limit reached for this seminar."
            })

        # 2️⃣ Check duplicate email
        if Feedback.objects.filter(seminar=seminar, student_email=student_email).exists():
            return render(request, "app1/submit_feedback.html", {
                "seminar": seminar,
                "error": "You have already submitted feedback."
            })

        # 3️⃣ Save feedback
        Feedback.objects.create(
            seminar=seminar,
            student_name=request.POST.get("student_name"),
            student_email=student_email,
            q1=request.POST.get("q1"),
            q2=request.POST.get("q2"),
            q3=request.POST.get("q3"),
            q4=request.POST.get("q4"),
            q5=request.POST.get("q5"),
        )
        return render(request, "app1/feedback.html", {
            "seminar": seminar,
            "success": "Feedback submitted successfully!"
        })

    return render(request, "app1/feedback.html", {"seminar": seminar})