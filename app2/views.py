from django.shortcuts import render, redirect
from django.contrib.auth.hashers import make_password, check_password
from .models import *
from django.contrib.auth import authenticate, logout as l
from django.contrib import messages
from app1.models import *




def login(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        try:
            admin = Admin.objects.get(email=email)

            if check_password(password, admin.password):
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
        submitted = Feedback.objects.filter(seminar=s).values('student_email').distinct().count()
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
        total_students = req.POST.get('total_students')
        led_by=req.POST.get('led_by')

        seminar = Seminar.objects.create(
            topic=topic,
            faculty=faculty,
            date=date,
            time=time,
            total_students=total_students,
            led_by=led_by
        )

        return redirect('dashboard')

    return render(req, 'APP2/seminar.html')




def admin_list(request):
    admin_id = request.session.get("admin_id")
    if not admin_id:
        return redirect("login")

    admins = Admin.objects.all()

    current_admin = ""
    try:
        admin_obj = Admin.objects.get(id=admin_id)
        current_admin = admin_obj.email
    except Admin.DoesNotExist:
        pass

    return render(request, "APP2/admin_list.html", {
        "admins": admins,
        "current_admin": current_admin
    })

def add_admin(request):
    admin_id = request.session.get("admin_id")
    if not admin_id:
        return redirect("login")

    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        Admin.objects.create(
            email=email,
            password=make_password(password),
            is_active=True
        )
        return redirect("admin_list")

    return render(request, "APP2/add_admin.html")


def edit_admin(request, admin_id):
    admin = Admin.objects.get(id=admin_id)

    if request.method == "POST":

        admin.email = request.POST.get("email")

        new_password = request.POST.get("password")

        if new_password and new_password.strip() != "":
            admin.password = make_password(new_password)
        admin.save()
        return redirect("admin_list")  # change to your URL name if different

    return render(request, "edit_admin.html", {
        "admin": admin
    })

def delete_admin(request, admin_id):
    if request.method == "POST":
        current_admin_id = request.session.get("admin_id")
        if not current_admin_id:
            return redirect("login")
        try:
            admin = Admin.objects.get(id=admin_id)
            if admin.id == current_admin_id:
                return redirect("admin_list")
            admin.delete()
        except Admin.DoesNotExist:
            pass
    return redirect("admin_list")


def deactivate_admin(request, admin_id):
    current_admin_id = request.session.get("admin_id")
    if not current_admin_id:
        return redirect("login")

    try:
        admin = Admin.objects.get(id=admin_id)

        if admin.id == current_admin_id:
            messages.error(request, "You cannot deactivate your own account while logged in.")
            return redirect("admin_list")

        admin.is_active = False
        admin.save()
        messages.success(request, "Admin has been deactivated successfully.")

    except Admin.DoesNotExist:
        messages.error(request, "Admin not found.")

    return redirect("admin_list")

def activate_admin(request, admin_id):
    current_admin_id = request.session.get("admin_id")
    if not current_admin_id:
        return redirect("login")

    try:
        admin = Admin.objects.get(id=admin_id)
        admin.is_active = True
        admin.save()
    except Admin.DoesNotExist:
        pass

    return redirect("admin_list")

def view_admin(request, admin_id):
    current_admin_id = request.session.get("admin_id")
    if not current_admin_id:
        return redirect("login")
    try:
        admin = Admin.objects.get(id=admin_id)
    except Admin.DoesNotExist:
        return redirect("admin_list")
    # seminars = Seminar.objects.filter(created_by=admin)
    return render(request, "APP2/view_admin.html", {
        "admin": admin,
        # "seminars": seminars
    })


def logout(request):

    admin_id = request.session.get("admin_id")

    if request.method == "POST":
        request.session.flush()
        return redirect("login")

    current_email = ""
    if admin_id:
        try:
            admin = Admin.objects.get(id=admin_id)
            current_email = admin.email
        except Admin.DoesNotExist:
            pass

    return render(request, "logout.html", {
        "current_admin_email": current_email
    })

def feedback_list(request):

    admin_id = request.session.get("admin_id")
    if not admin_id:
        return redirect("login")

    feedbacks = Feedback.objects.select_related('seminar').all()

    return render(request, "APP2/feedback_list.html", {
        "feedbacks": feedbacks
    })



