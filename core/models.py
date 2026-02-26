from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Student(models.Model):
    # 按照任务书要求更新字段 [cite: 19]
    student_id = models.CharField("学号", max_length=20, unique=True) # 学号必须唯一 [cite: 20]
    name = models.CharField("姓名", max_length=50)
    gender = models.CharField("性别", max_length=10, blank=True)
    birth_date = models.DateField("出生日期", null=True, blank=True) # 替换原来的 age [cite: 23]
    class_name = models.CharField("班级", max_length=50, blank=True)
    phone = models.CharField("电话", max_length=30, blank=True)
    created_at = models.DateTimeField("创建时间", auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.student_id})"

# 新增：成绩表 [cite: 31, 32]
class Grade(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, verbose_name="学生") # 外键关联 [cite: 33, 42]
    course_name = models.CharField("课程名称", max_length=100) # [cite: 34]
    score = models.IntegerField("成绩", validators=[MinValueValidator(0), MaxValueValidator(100)]) # 0~100整数 [cite: 35]
    semester = models.CharField("学期", max_length=20) # [cite: 36]

    def __str__(self):
        return f"{self.student.name} - {self.course_name}: {self.score}"