from django.contrib import admin
from .models import*

 
#Register your models here.
#admin username = admin , password = admin

#models = django.apps.apps.get_models() # put all models in a list []

#for model in models:#making a loop to register all models 
    #try:
        #admin.site.register(model)
    #except admin.sites.AlreadyRegistered:#for duplicate models that already registered
        #pass


admin.site.register(Instructor)
admin.site.register(Category)
admin.site.register(Student)
admin.site.register(Lesson)


class LessonInLine(admin.TabularInline):
    model = Lesson 
    extra = 1

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    inlines = [LessonInLine]

@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('student','course','status')
    list_filter = ('status', 'course')















#class InstructorAdmin(admin.ModelAdmin)
#   fields = ['full_name',('email','bio')] ---> () make a groupe in admin panel
#   
#   fieldsets = (
#       ('section1,{'fields':('full_name', 'email') 
#       }),----> make section within a form in admin panel
#   )
#
#-----> help texts must added within models with help_text syntax
#
#admin.site.register(Instructor, InstructorAdmin)
#
#----------------------------------------------------------------------------------------------------------------------------------------------
#from django import forms ----> make forms within admin panel 
# 
#class InstructorForm(forms.ModelForm):-----> make form within admin site
#   def __init__(self, *args, **kwargs):
#       super(InstructorForm, self).__init__(*args, **kwargs)
#       self.fields['full_name'].help_text = 'help text'
#       
#       class Meta:
#           model = Instructor
#           exclude = ('date_of_membership',)
#
#class InstructorFormAdmin(admin.ModelAdmin):----> class that with that register our form in admin panel
#   form = InstructorForm 
#
#admin.site.register(Instructor, InstructorFormAdmin)---->register admin form
#
#----------------------------------------------------------------------------------------------------------------------------------------------
