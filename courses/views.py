from django.shortcuts import render
from django.http import HttpResponse,JsonResponse
from rest_framework import viewsets, mixins, status
from rest_framework.decorators import action
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from .models import Course
from .serializers import(
    CourseListSerializer,
    CourseDetailSerializer,
    CourseCreateSerializer,
)
# Create your views here.

class Courseviewset(mixins.ListModelMixin,mixins.RetrieveModelMixin,mixins.CreateModelMixin,viewsets.GenericViewSet):
    permission_classes = [AllowAny]

    def get_queryset(self):

        queryset = Course.objects.select_related('instructor','category')

        if self.action == 'publish':
            return queryset

        queryset = queryset.filter(status='PUBLISHED')

        if self.action == 'retrieve':
            queryset = queryset.prefetch_related('lessons')

        return queryset

    def get_serializer_class(self):
        serializer_classes = {
            'list': CourseListSerializer,
            'retrieve': CourseDetailSerializer,
            'create': CourseCreateSerializer,
            'publish': CourseDetailSerializer,
        }

        return serializer_classes.get(self.action,CourseListSerializer)

    @action(
        detail=True,
        methods=['post'],
        permission_classes = [AllowAny]
    )

    def publish(self,request,pk=None):
        course = self.get_object()

        if not course.lessons.exists():
            return Response(
                {
                    'error':'A course must have at least on lesson to be published'
                },
                status=status.HTTP_400_BAD_REQUEST
            )
        course.status = 'PUBLISHED'
        course.save(update_fields=['status'])

        return Response(
            {
                'message':'Course published successfully'
            },
            status=status.HTTP_200_OK
        )