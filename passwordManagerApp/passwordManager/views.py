from django.shortcuts import render
from django.http import HttpResponse


def index(request):
    return HttpResponse("Hello, world")

def login(request):
    context = {}
    return render(request, "passwordManager/html/login.html", context)