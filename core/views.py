from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q
from django.shortcuts import render
from .models import Student
from django.shortcuts import render, get_object_or_404
from .models import Student, Grade
from django import forms

def home(request):
    return render(request, "home.html")

class StudentList(LoginRequiredMixin, ListView):
    model = Student
    template_name = "student_list.html" # 确保你在 templates 里建了这个文件
    context_object_name = "students"
    login_url = "accounts:login"
    paginate_by = 10  # 满足任务书要求：每页展示10条

    # 满足任务书要求：按姓名或学号模糊搜索
    def get_queryset(self):
        queryset = super().get_queryset()
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(
                Q(name__icontains=query) | Q(student_id__icontains=query)
            )
        return queryset.order_by('student_id')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['query'] = self.request.GET.get('q', '') # 把搜索词传回前端
        return context

class StudentCreate(CreateView):
    model = Student
    fields = ["student_id", "name", "gender", "birth_date", "class_name", "phone"]
    template_name = "student_form.html"
    success_url = reverse_lazy("core:student_list")

    # 新增下面这段代码
    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        # 强制把出生日期渲染成原生的日历选择器
        form.fields['birth_date'].widget = forms.DateInput(attrs={'type': 'date'})
        return form


class StudentUpdate(UpdateView):
    model = Student
    fields = ["name", "gender", "birth_date", "class_name", "phone"]
    template_name = "student_form.html"
    success_url = reverse_lazy("core:student_list")

    # 新增下面这段代码
    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        # 强制把出生日期渲染成原生的日历选择器
        form.fields['birth_date'].widget = forms.DateInput(attrs={'type': 'date'})
        return form

class StudentDelete(DeleteView):
    model = Student
    template_name = "student_confirm_delete.html"
    success_url = reverse_lazy("core:student_list")

# ==================== 成绩管理模块 ====================

class GradeList(LoginRequiredMixin, ListView):
    model = Grade
    template_name = "grade_list.html"
    context_object_name = "grades"
    login_url = "accounts:login"

    def get_queryset(self):
        # 只查询当前选中的这位学生的成绩
        self.student = get_object_or_404(Student, pk=self.kwargs['student_id'])
        return Grade.objects.filter(student=self.student).order_by('-semester')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # 把当前学生对象传给前端，方便显示名字
        context['student'] = self.student
        return context


class GradeCreate(LoginRequiredMixin, CreateView):
    model = Grade
    fields = ["course_name", "score", "semester"]  # 录入成绩不显示学生选项，后台自动绑定
    template_name = "grade_form.html"
    login_url = "accounts:login"

    def form_valid(self, form):
        # 自动将当前成绩绑定到对应的学生身上
        student = get_object_or_404(Student, pk=self.kwargs['student_id'])
        form.instance.student = student
        return super().form_valid(form)

    def get_success_url(self):
        # 添加成功后跳回该学生的成绩列表
        return reverse_lazy("core:grade_list", kwargs={'student_id': self.kwargs['student_id']})

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['student'] = get_object_or_404(Student, pk=self.kwargs['student_id'])
        return context


class GradeUpdate(LoginRequiredMixin, UpdateView):
    model = Grade
    fields = ["course_name", "score", "semester"]
    template_name = "grade_form.html"
    login_url = "accounts:login"

    def get_success_url(self):
        return reverse_lazy("core:grade_list", kwargs={'student_id': self.object.student.pk})


class GradeDelete(LoginRequiredMixin, DeleteView):
    model = Grade
    template_name = "student_confirm_delete.html" # 可以复用刚才写好的删除确认页面
    login_url = "accounts:login"

    def get_success_url(self):
        return reverse_lazy("core:grade_list", kwargs={'student_id': self.object.student.pk})

# ====== 新增：学生专属视图 ======
class MyGradeList(LoginRequiredMixin, ListView):
    model = Grade
    template_name = "grade_list.html"
    context_object_name = "grades"
    login_url = "accounts:login"

    def get_queryset(self):
        # 通过当前登录的 username 去匹配 student_id
        # 如果找不到这个学号，会直接返回 404 页面
        student = get_object_or_404(Student, student_id=self.request.user.username)
        return Grade.objects.filter(student=student).order_by('-semester')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # 把学生信息传给前端
        context['student'] = get_object_or_404(Student, student_id=self.request.user.username)
        # 设置一个标记，告诉前端“这是学生自己看，不要显示修改和删除按钮”
        context['is_student_view'] = True
        return context