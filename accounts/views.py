from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import CustomRegisterForm  # 引入刚才写的带验证码的注册表单

def register(request):
    if request.method == "POST":
        # 使用 CustomRegisterForm
        form = CustomRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()   # 写入数据库
            login(request, user) # 自动登录
            return redirect("home")
    else:
        # 使用 CustomRegisterForm
        form = CustomRegisterForm()
    return render(request, "accounts/register.html", {"form": form})