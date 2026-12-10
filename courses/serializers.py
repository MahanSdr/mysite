from rest_framework import serializers
from .models import*

class InstructorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Instructor
        fields = ['full_name', 'email']

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
       model = Category
       fields = ['name', 'slug']

class CourseSerializers(serializers.ModelSerializer):

    title = serializers.CharField(min_length=5)

    instructor = InstructorSerializer(read_only=True)
    category = CategorySerializer(read_only=True)

    instructor_id = serializers.PrimaryKeyRelatedField(
        queryset=Instructor.objects.all(),
        source='instructor',
        write_only=True
    )

    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        source='category',
        write_only=True
    )

    def validate_price(self, value):
        if value < 0:
            raise serializers.ValidationError(
                "Price cannot be negative."
            )
        return value

    def validate(self, attrs):
        status = attrs.get(
            'status',
            self.instance.status if self.instance else None
        )

        if status == 'PUBLISHED':

            if self.instance is None:
                raise serializers.ValidationError({
                    'status': 'A published course must have at least one lesson.'
                })

            has_lesson = self.instance.lessons.exists()

            if not has_lesson:
                raise serializers.ValidationError({
                    'status': 'A published course must have at least one lesson.'
                })

        return attrs

    class Meta:
        model = Course
        fields = '__all__'
        read_only_fields = ['status']

class StudentSerializers(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'

class Enrollmentserializers(serializers.ModelSerializer):
    class Meta:
        model = Enrollment
        fields = '__all__'

class LessonSerializers(serializers.ModelSerializer):
    class Meta:
        model = Lesson
        fields = '__all__'

class CourseListSerializer(serializers.ModelSerializer):

    instructor = InstructorSerializer(read_only=True)
    category = CategorySerializer(read_only=True)

    class Meta:
        model = Course
        fields = '__all__'
        read_only_fields = ['status']

class CourseDetailSerializer(serializers.ModelSerializer):

    instructor = InstructorSerializer(read_only=True)
    category = CategorySerializer(read_only=True)

    lessons = LessonSerializers(
        many=True,
        read_only=True
    )

    class Meta:
        model = Course
        fields = '__all__'
        read_only_fields = ['status']

class CourseCreateSerializer(serializers.ModelSerializer):
    instructor_id = serializers.PrimaryKeyRelatedField(
        queryset = Instructor.objects.all(),
        source = 'instructor',
        write_only = True
    )

    category_id = serializers.PrimaryKeyRelatedField(
        queryset = Category.objects.all(),
        source = 'category',
        write_only = True 
    )

    class Meta:
        model = Course
        fields = [
            'id',
            'title',
            'price',
            'instructor_id',
            'category_id',
        ]

        extra_kwargs = {
            'title' : {'min_length':5}
        }

    def validate_price(self,value):
        if value < 0:
            raise serializers.ValidationError(
                'price cannot be negative.'
            )
        return value