from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    # --- 管理员：学生管理 ---
    path("list/", views.StudentList.as_view(), name="student_list"),
    path("add/", views.StudentCreate.as_view(), name="student_add"),
    path("<int:pk>/edit/", views.StudentUpdate.as_view(), name="student_edit"),
    path("<int:pk>/delete/", views.StudentDelete.as_view(), name="student_delete"),

    # --- 管理员：成绩管理 ---
    path("<int:student_id>/grades/", views.GradeList.as_view(), name="grade_list"),
    path("<int:student_id>/grades/add/", views.GradeCreate.as_view(), name="grade_add"),
    path("grades/<int:pk>/edit/", views.GradeUpdate.as_view(), name="grade_edit"),
    path("grades/<int:pk>/delete/", views.GradeDelete.as_view(), name="grade_delete"),

    # 👇 新增 --- 普通学生：查看我的成绩 ---
    path("my_grades/", views.MyGradeList.as_view(), name="my_grades"),
]