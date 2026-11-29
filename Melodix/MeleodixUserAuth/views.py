from django.shortcuts import render , redirect
from django.contrib import messages
from MeleodixHome.models import *
from django.http import JsonResponse
from django.db.models import Q
import secrets
import string

def user_login(request):
    return render(request,"user_login.html")

def user_login_success(request):
    print(request.POST)
    if request.method != "POST":
        messages.error(request,"Invalid Request Method , Unauthorized ")
        return redirect("user_login")
    else:
        email = request.POST.get("email","")
        password = request.POST.get("password","")

        if not email or not password:
            messages.error(request, "Email and password are required ")
            return redirect("user_login")
        else:
            user_details = User.objects.filter(email=email).first()
            print(user_details)

            if user_details is None:
                messages.error(request, "User details not found")
                return redirect("user_login")
            else:
                if user_details.check_password(password):
                    messages.success(request, "Login Successful ")
                    request.session.cycle_key()
                    request.session["user_id"] = user_details.user_id
                    request.session["user_name"] = user_details.user_name
                    request.session["user_logged_in"] = True

                    return redirect("/")
                else:
                    messages.error(request, "Invalid username / Password  ")
                    return redirect("user_login")
        return redirect("user_login")

def register_user(request):
    return render(request, "user_register.html")

def check_username(request):
    if request.method != "POST":
        return JsonResponse({
            "status":False,
            "message":"Method Not Allowed",
        },status=200)
    else:
        username = request.POST.get("username","")
        if username == "":
            return JsonResponse({
                "status":False,
                "message":"Please enter valid username"
            },status=200)
        else:
            user_details = User.objects.filter(user_name=username).first()
            if user_details is None:
                return JsonResponse({
                    "status": True,
                    "message": "Username is avaliable"
                }, status=200)
            else:
                return JsonResponse({
                    "status": False,
                    "message": "Username is not avaliable"
                }, status=200)

def register_user_success(request):
    if request.method != "POST":
        messages.error(request,"Invalid Request Method , Unauthorized ")
        return redirect("register_user")
    else:
        username = request.POST.get("user_name","")
        email = request.POST.get("email","")
        password = request.POST.get("password","")
        confirm_password = request.POST.get("confirm_password","")
        if password != confirm_password:
            messages.error(request,"Passwords do not match")
            return redirect("register_user")
        else:
            user_details = User.objects.filter(
                Q(email=email) | Q(user_name=username)
            ).first()
            if user_details is None:
                user_details = User(
                    email=email,
                    user_name=username,
                )

                user_details.set_password(password)
                user_details.save()
                messages.success(request, "Login Successful , you can now login into your account")
                return redirect("register_user")
            else:
                messages.error(request, "User with this email already found")
                return redirect("register_user")
        return render(request, "user_register.html")


