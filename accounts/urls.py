from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
from .forms import CustomLoginForm  # 引入我们刚写的表单

app_name = "accounts"

urlpatterns = [
    path("register/", views.register, name="register"),
    # 修改这一行，加上 authentication_form=CustomLoginForm
    path("login/", auth_views.LoginView.as_view(
        template_name="accounts/login.html",
        authentication_form=CustomLoginForm
    ), name="login"),

    path("logout/", auth_views.LogoutView.as_view(next_page="home"), name="logout"),
]