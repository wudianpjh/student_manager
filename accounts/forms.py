from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User
from captcha.fields import CaptchaField
from django import forms
from core.models import Student  # 🌟 引入学生表，用来做校验


class CustomLoginForm(AuthenticationForm):
    captcha = CaptchaField(label='验证码', error_messages={'invalid': '验证码输入错误，请重试'})


class CustomRegisterForm(UserCreationForm):
    captcha = CaptchaField(label='验证码', error_messages={'invalid': '验证码输入错误，请重试'})

    class Meta:
        model = User
        fields = ("username",)

        # 🌟 核心魔法：重写用户名的校验逻辑

    def clean_username(self):
        username = self.cleaned_data.get('username')

        # 1. 检查学号是否在底层学籍库中存在
        if not Student.objects.filter(student_id=username).exists():
            raise forms.ValidationError("学号不存在！请联系教师先录入您的学籍档案。")

        # 2. 检查这个学号是不是已经被别人注册过了（防止顶替）
        if User.objects.filter(username=username).exists():
            raise forms.ValidationError("该学号已被注册！")

        return username