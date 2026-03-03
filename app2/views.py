from django.shortcuts import render, redirect
from django.contrib.auth.hashers import make_password, check_password
from .models import *


def login(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        try:
            admin = Admin.objects.get(email=email)

            if admin.password == password:  # or check_password(password, admin.password) if hashed
                # Set session
                request.session['admin_id'] = admin.id
                return redirect("dashboard")
            else:
                return render(request, "login.html", {
                    "error": "Invalid Password"
                })

        except Admin.DoesNotExist:
            return render(request, "login.html", {
                "error": "Admin not found"
            })

    return render(request, "login.html")

def dashboard(req):

    admin_id = req.session.get("admin_id")
    if not admin_id:
        return redirect("login")

    try:
        Admin.objects.get(id=admin_id, is_active=True)
    except Admin.DoesNotExist:
        return redirect("login")

    seminars = Seminar.objects.all()
    total_seminar = Seminar.objects.count()
    seminar_data = []

    for s in seminars:
        submitted = Feedback.objects.filter(seminar=s).values('email').distinct().count()
        remaining = s.total_students - submitted

        seminar_data.append({
            'seminar': s,
            'submitted': submitted,
            'remaining': remaining,
            'total_students': s.total_students,
        })

    return render(req, 'APP2/dashboard.html', {
        'seminar_data': seminar_data,
        'total_seminar': total_seminar
    })



def seminar(req):

    admin_id = req.session.get("admin_id")
    if not admin_id:
        return redirect("login")

    if req.method == "POST":
        topic = req.POST.get('topic')
        faculty = req.POST.get('faculty')
        date = req.POST.get('date')
        time = req.POST.get('time')
        total_student = req.POST.get('total_students')

        seminar = Seminar.objects.create(
            topic=topic,
            faculty=faculty,
            date=date,
            time=time,
            total_students=total_student
        )

        questions = req.POST.getlist('question')

        for q in questions:
            if q.strip() != "":
                Question.objects.create(
                    seminar=seminar,
                    question_text=q
                )

        return redirect('dashboard')

    return render(req, 'APP2/seminar.html')



def add_admin(req):

    admin_id = req.session.get("admin_id")
    if not admin_id:
        return redirect("login")

    if req.method == "POST":
        username = req.POST.get("username")
        password = req.POST.get("password")

        Admin.objects.create(
            username=username,
            password=make_password(password),
            is_active=True
        )

        return redirect("dashboard")

    return render(req, 'APP2/add_admin.html')

def logout(req):
    req.session.flush()
    return redirect('login')