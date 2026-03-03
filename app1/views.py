from django.shortcuts import render
from django.http import HttpResponse

def feedback(req):
    return render(req,'APP1/feedback-form.html')
