from django.contrib import admin
from django.urls import path
from MeleodixHome import views as Home
from MeleodixUserAuth import views as UserAuth

urlpatterns = [
    path('', Home.home , name="home"),
    path('login',UserAuth.user_login , name="user_login"),
    path('user_login_success',UserAuth.user_login_success,name="user_login_success"),
    path('register_user',UserAuth.register_user,name='register_user'),
    path('check_username',UserAuth.check_username,name="check_username"),
    path('register_user_success',UserAuth.register_user_success,name="register_user_success")
]
