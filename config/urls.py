# config/urls.py
from django.contrib import admin
from django.urls import path, include
from core import views as core_views

urlpatterns = [
    path("admin/", admin.site.urls),

    # 首页（你现在有 home 页面就保留）
    path("", core_views.home, name="home"),

    # 账户系统：/accounts/login/ /accounts/register/
    path("accounts/", include(("accounts.urls", "accounts"), namespace="accounts")),

    # 学生管理
    path("students/", include("core.urls")),

    # 验证码
    path('captcha/', include('captcha.urls')),
]
