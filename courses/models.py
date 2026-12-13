from django.db import models
from django.core.validators import MinValueValidator
from django.db.models import Q
from django.contrib.auth.models import User
from django.conf import settings

# Create your models here.
class Instructor(models.Model):
    full_name = models.CharField(max_length=200)
    email = models.EmailField(unique=True)
    bio = models.TextField(blank=True)
    date_of_membership = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name}"

    class Meta:
        ordering = ['full_name', 'date_of_membership']

class Category(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['name']


class Course(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0, validators=[MinValueValidator(0)])#دسیمال فیلد برای فیلد قیمت و استفاده از ولیدیتور برای جلوگیری از قیمت منفی 

    class Stages(models.TextChoices):
        Starter = "STARTER", "Starter"
        Intermediate = "INTERMEDIATE", "Intermediate"
        Advanced = "ADVANCED", "Advanced"

    stage = models.CharField(max_length=15 ,choices=Stages.choices, default=Stages.Starter)
    created_at = models.DateTimeField(auto_now_add=True)
    instructor = models.ForeignKey(Instructor, on_delete=models.PROTECT)#با حذف استاد دوره حذف نشود 
    category = models.ForeignKey(Category, on_delete=models.PROTECT)#با حذف کتگوری دوره حذف نشود

    class Status(models.TextChoices):
        DRAFT = "DRAFT", "Draft"
        PUBLISHED = "PUBLISHED", "Published"

    status = models.CharField(max_length=10, choices=Status.choices, default=Status.DRAFT)

    def __str__(self):
        return f"Course name = {self.title} , Stage = {self.stage} , Instructor = {self.instructor}"

    class Meta:
        ordering = ['title', 'created_at']

class Student(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
    )
    full_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    date_of_membership = models.DateField(auto_now_add=True)


    def __str__(self):
        return f"students full name = {self.full_name}"

    class Meta():
        ordering = ['full_name', 'email']

class Enrollment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    status = models.BooleanField(default=True, null=True)#True = Active, False = Deactive, none = ongoing 
    date_of_enrollment = models.DateField(auto_now_add=True)

    class Meta():#only on aktive course for course 
        constraints = [
            models.UniqueConstraint(
                fields=['student', 'course'],
                condition=Q(status=True),
                name='unique_active_registration'
            )
        ]

        ordering = ['-status', 'date_of_enrollment'] 

    def __str__(self):
        if self.status == True:
            return f"for student student full name = {self.student}, in Course ={self.course} "
        elif self.status == False:
            return f"{self.student} : This Student enrollment in this course [{self.course}] is deactivated"
        else:
            return f"this students[{self.student}] Enrollment is in Ongoing Status in this course : {self.course}"

class Lesson(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="lessons")
    order = models.PositiveSmallIntegerField()

    class Meta():#every lesson has it own ordering number 
        constraints = [
            models.UniqueConstraint(
                fields=["course", "order"],
                name = 'unique_lesson_order_per_course'
            )
        ]

        ordering = ['course', 'order']

    def __str__(self):
        return f"{self.title} - {self.course.title}"

