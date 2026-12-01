from django.contrib import admin
from courses.models import*
 
# Register your models here.
#admin username = admin , password = admin

admin.site.register(Instructor)
admin.site.register(Category)
admin.site.register(Course)
admin.site.register(Student)
admin.site.register(Enrollment)


