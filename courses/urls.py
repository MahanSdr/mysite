from django.urls import path, include
from .views import Courseviewset
from rest_framework.routers import DefaultRouter

router = DefaultRouter()

router.register('courses',Courseviewset,basename='course')

urlpatterns = [
    path('api/',include(router.urls)),
]