from django.urls import path, include
from .views import Courseviewset, check_delete_permission
from rest_framework.routers import DefaultRouter

router = DefaultRouter()

router.register('courses',Courseviewset,basename='course')

urlpatterns = [
    path('api/',include(router.urls)),
    path('check-permission', check_delete_permission, name='checkpermnission')
]