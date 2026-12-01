from django.db import models
from django.core.validators import MinValueValidator
from django.db.models import Q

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
    full_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    date_of_membership = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"students full name = {self.full_name}"

class Enrollment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    class Status_choices(models.TextChoices):
        ACTIVE  = 'Active', 'ACTIVE'
        CANCELLED = 'Cancelled', 'CANCELLED'

    status = models.CharField(max_length=15, choices=Status_choices.choices, default=Status_choices.CANCELLED)
    date_of_enrollment = models.DateField(auto_now_add=True)

    class Meta():
        constraints = [
            models.UniqueConstraint(
                fields=['student', 'course'],
                condition=Q(status='active'),
                name='unique_active_registration'
            )
        ]

        ordering = ['status', 'date_of_enrollment'] 

    def __str__(self):
        return f"status = {self.status}"

class Lesson(models.Model):
    title = models.CharField(max_length=200)
