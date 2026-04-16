from django.shortcuts import render, redirect
from django.contrib.auth.hashers import make_password, check_password
from .models import *
from django.contrib.auth import authenticate, logout as l
from django.contrib import messages
from app1.models import *
from datetime import datetime
from django.core.paginator import Paginator
from django.db.models import Q






def login(request):
        if request.method == "POST":
            email = request.POST.get("email")
            password = request.POST.get("password")

            try:
                admin = Admin.objects.get(email=email)

                if not admin.is_active:
                    return render(request, "login.html", {
                        "error": "Your account is deactivated. Contact admin."
                    })

                if check_password(password, admin.password):
                    request.session['admin_id'] = admin.id
                    request.session.set_expiry(7200)
                    request.session.modified = True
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



def dashboard(request):
        if not request.session.get("admin_id"):
            return redirect("login")

        # ✅ HERE
        admin_id = request.session.get("admin_id")
        current_admin = ""
        try:
            admin_obj = Admin.objects.get(id=admin_id)
            current_admin = admin_obj.email
        except Admin.DoesNotExist:
            pass

        latest_seminar = Seminar.objects.order_by('-datetime').first()

        if latest_seminar:
            total_students = latest_seminar.total_students
            submitted_count = Feedback.objects.filter(seminar=latest_seminar).count()
            remaining_count = total_students - submitted_count

            seminar_data = {
                'seminar': latest_seminar,
                'submitted': submitted_count,
                'remaining': remaining_count,
                'total_students': total_students
            }
        else:
            seminar_data = None

        latest_feedbacks = Feedback.objects.select_related('seminar').order_by('-id')[:5]
        latest_seminars = Seminar.objects.order_by('-datetime')[:5]

        context = {
            'seminar_data': seminar_data,
            'total_seminar': Seminar.objects.count(),
            'latest_feedbacks': latest_feedbacks,
            'latest_seminars': latest_seminars,
            'current_admin': current_admin   # ✅ HERE
        }

        return render(request, 'App2/dashboard.html', context)


def seminar(req):
        admin_id = req.session.get("admin_id")
        if not admin_id:
            return redirect("login")

        # ✅ ADD THIS BLOCK
        current_admin = ""
        try:
            admin = Admin.objects.get(id=admin_id)
            current_admin = admin.email
        except Admin.DoesNotExist:
            admin = None

        if req.method == "POST":
            topic = req.POST.get('topic')
            faculty = req.POST.get('faculty')
            datetime = req.POST.get('datetime')
            total_students = req.POST.get('total_students')
            led_by = req.POST.get('led_by')

            Seminar.objects.create(
                topic=topic,
                faculty=faculty,
                datetime=datetime,
                total_students=total_students,
                led_by=led_by,
                created_by=admin
            )

            return redirect('dashboard')

        return render(req, 'App2/seminar.html', {
            'current_admin': current_admin   # ✅ ADD THIS
        })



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

            # ✅ ONLY change status
            is_active = request.POST.get("is_active")
            admin.is_active = True if is_active == "True" else False

            new_password = request.POST.get("password")
            if new_password and new_password.strip():
                admin.password = make_password(new_password)

            admin.save()
            return redirect("admin_list")

        return render(request, "edit_admin.html", {"admin": admin})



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

        # FIXED indentation + added count
        seminar= Seminar.objects.filter(created_by=admin)
        total_seminars = seminar.count()

        return render(request, "APP2/view_admin.html", {
            "admin": admin,
            "seminars": seminar,
            "total_seminars": total_seminars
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

        current_admin = ""
        try:
            admin_obj = Admin.objects.get(id=admin_id)
            current_admin = admin_obj.email
        except Admin.DoesNotExist:
            pass

        feedbacks = Feedback.objects.select_related('seminar').order_by('-submitted_at')

        query = request.GET.get('q')

        if query:
            query = query.strip().lower()

            feedbacks = feedbacks.filter(
                Q(student_name__icontains=query) |
                Q(student_email__icontains=query) |
                Q(seminar__topic__icontains=query)
            )

        paginator = Paginator(feedbacks, 5)
        page_number = request.GET.get('page')
        page_obj = paginator.get_page(page_number)

        return render(request, "APP2/feedback_list.html", {
            "feedbacks": page_obj,
            "page_obj": page_obj,
            "query": query,
            "current_admin": current_admin
        })
def seminar_list(request):
        admin_id = request.session.get("admin_id")
        if not admin_id:
            return redirect("login")

        # ✅ ADD THIS
        current_admin = ""
        try:
            admin_obj = Admin.objects.get(id=admin_id)
            current_admin = admin_obj.email
        except Admin.DoesNotExist:
            pass

        seminars = Seminar.objects.all().order_by('-datetime')

        query = request.GET.get('q')

        if query:
            query = query.strip()
            seminars = seminars.filter(
                Q(topic__icontains=query) |
                Q(faculty__icontains=query)
            )
            if not seminars.exists():
                return render(request, "APP2/seminar_list.html", {
                    "seminars": [],
                    "page_obj": None,
                    "query": query,
                    "current_admin": current_admin,   # ✅ ADD HERE ALSO
                    "total_count": 0
                })

        paginator = Paginator(seminars, 5)
        page_number = request.GET.get('page')
        page_obj = paginator.get_page(page_number)

        return render(request, "APP2/seminar_list.html", {
            "seminars": page_obj,
            "page_obj": page_obj,
            "query": query,
            "current_admin": current_admin,   # ✅ ADD HERE
            "total_count": seminars.count()   # (you are using this in template)
        })
def view_seminar(request, id):
        if not request.session.get("admin_id"):
            return redirect("login")

        try:
            seminar = Seminar.objects.get(id=id)
        except Seminar.DoesNotExist:
            return redirect('seminar_list')
        feedbacks = Feedback.objects.filter(seminar=seminar)

        total_feedback = feedbacks.count()
        unique_students = feedbacks.values('student_email').distinct().count()
        remaining_seats = seminar.total_students - unique_students

        return render(request, "APP2/view_seminar.html", {
            "seminar": seminar,
            "feedbacks": feedbacks,
            "total_feedback": total_feedback,
            "unique_students": unique_students,
            "remaining_seats": remaining_seats
        })




def edit_seminar(request, id):
        try:
            seminar = Seminar.objects.get(id=id)
        except Seminar.DoesNotExist:
            return redirect('seminar_list')

        if request.method == "POST":
            seminar.topic = request.POST.get("topic")
            seminar.faculty = request.POST.get("faculty")

            datetime_input = request.POST.get("datetime")

            if datetime_input:
                dt = datetime.strptime(datetime_input, "%Y-%m-%dT%H:%M")
                seminar.datetime = dt

            seminar.total_students = request.POST.get("total_students")
            seminar.led_by = request.POST.get("led_by")

            seminar.save()
            return redirect('seminar_list')

        return render(request, "APP2/edit_seminar.html", {
            "seminar": seminar
        })



def delete_seminar(request, id):
        if request.method == "POST":
            try:
                seminar = Seminar.objects.get(id=id)
                seminar.delete()
                messages.success(request, "Seminar deleted successfully.")
            except Seminar.DoesNotExist:
                messages.error(request, "Seminar not found.")

        return redirect('seminar_list')