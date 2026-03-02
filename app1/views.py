from django.shortcuts import render
from django.http import HttpResponse

def home(req):
    return render(req,'APP1/home.html')

def feedback(req):
    return render(req,'APP1/feedback-form.html')
