from django_filters import FilterSet
from .models import Course

class CourseFilter(FilterSet):
    class Meta:
        model = Course
        fields = {
            'course_name': ['exact', 'icontains'],
            'category': ['exact', 'icontains'],
            'price': ['gt', 'lt'],
            'level': ['exact'],
        }