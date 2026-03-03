from urllib import request

from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import *
from django.contrib.auth.hashers import make_password, check_password
from django.contrib.auth import authenticate, logout, login
def login(req):
     if req.method == "POST":
        username = req.POST.get('username')
        password = req.POST.get('password')
        try:
            data = Admin.objects.get(username=username, is_active=True)
            if check_password(password, data.password):
                req.session['a_id'] = data.id
                return redirect('seminar')
            else:
                return render(req, 'APP2/login.html', {  'err':"INVALID PASSWORD" })
        except Admin.DoesNotExist:
                return render(req, "APP2/login.html", {"err": "Admin not found"})
     return render(req,'APP2/login.html')

def seminar(req):
    if req.method == "POST":
        topic=req.POST.get('topic')
        faculty=req.POST.get('faculty')
        date=req.POST.get('date')
        time=req.POST.get('time')
        total_student=req.POST.get('total_students')

        seminar=Seminar(topic=topic,faculty=faculty,date=date,time=time,total_students=total_student)
        seminar.save()

        question=req.POST.getlist('question')
        for q in question:
            if q.strip()!="":
                question=Question(seminar=seminar,question_text=q)
                question.save()
        return redirect('dashboard')
    return render(req,'APP2/seminar.html')


def dashboard(req):
    # admin_id = req.session.get("a_id")
    #
    # if not admin_id:
    #     return redirect("login")
    #
    # try:
    #     Admin.objects.get(id=admin_id, is_active=True)
    # except Admin.DoesNotExist:
    #     return redirect("login")
    semi = Seminar.objects.all()
    total_seminar = Seminar.objects.count()
    seminar_data = []

    for s in semi:
        submitted = Feedback.objects.filter(seminar=s).values('email').distinct().count()
        remaining = s.total_students - submitted

        seminar_data.append({
            'seminar': s,
            'submitted': submitted,
            'remaining': remaining,
            'total_students': s.total_students,
        })

    return render(req,'APP2/dashboard.html',{
        'seminar_data': seminar_data,
        'total_seminar': total_seminar
    })

def logout(req):
    req.session.flush()
    return redirect('login')

def add_admin(req):
  if not req.session.get("admin_id"):
      return  redirect("login")
  if req.method == "POST":
        username = req.POST.get("username")
        password = req.POST.get("password")
        Admin.objects.create(
              username=username,
               password=make_password(password),
               is_active=True
        )
        return redirect("dashboard")

  return render(req,'APP2/add_admin.html')
