from django.shortcuts import render
from django.http import HttpResponse,JsonResponse
from rest_framework import viewsets, mixins, status
from rest_framework.decorators import action,api_view
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from .models import Course,Student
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
from rest_framework.decorators import api_view
from rest_framework.response import Response


@api_view(['GET'])
def check_delete_permission(request):

    user = request.user

    # Authentication
    if not user.is_authenticated:
        return Response(
            {'detail': 'Authentication required.'},
            status=401
        )

    # Check Admin permission
    if user.is_staff:
        return Response({
            'message': 'You have permission to delete courses.',
            'user_type': 'Admin'
        })

    # Check Student
    if hasattr(user, 'student'):
        return Response({
            'message': 'You are authenticated but cannot delete courses.',
            'user_type': 'Student'
        }, status=403)

    return Response({
        'message': 'You do not have permission to delete courses.',
        'user_type': 'Regular User'
    }, status=403)