import logging

from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.http import HttpResponse
from django.shortcuts import render, redirect
from .models import UserInfo

logger = logging.getLogger(__name__)


def index(request):
    return HttpResponse("Hello, world")
#
# def login(request):
#     context = {}
#     return render(request, "passwordManager/html/login.html", context)


def login_view(request):
    if request.method == "POST":
        username = request.POST["email"]
        password = request.POST["password"]

        # user = authenticate(request, username=username, password=password)
        try:
            user_obj = User.objects.get(email=username)
            user = authenticate(request, username=user_obj.username, password=password)
        except User.DoesNotExist:
            user = None

        if user is not None:
            print("user logged in")
            logger.debug("User logged in")
            login(request, user)
            return redirect("home")
        else:
            print("user not logged in")
            logger.debug("user not logged in")
            return render(request, "passwordManager/html/login.html", {})

    return render(request, "passwordManager/html/login.html")

def home(request):
    saved_passwords = UserInfo.objects.filter(user=request.user)
    return render(request, "passwordManager/html/home.html", {"passwords": saved_passwords})