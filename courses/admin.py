from django.contrib import admin
import django.apps
 
# Register your models here.
#admin username = admin , password = admin

models = django.apps.apps.get_models() # put all models in a list []

for model in models:#making a loop to register all models 
    try:
        admin.site.register(model)
    except admin.sites.AlreadyRegistered:#for duplicate models that already registered
        pass

