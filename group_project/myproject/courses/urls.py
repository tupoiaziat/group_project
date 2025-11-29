from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import (
    UserViewSet, CourseListAPIView, CourseDetailAPIView,
    LessonViewSet,
    AssignmentViewSet, ExaExamListAPIView, ReviewListAPIView, RegisterView, CustomLoginView, LogoutView
)

router = DefaultRouter()
router.register(r'users', UserViewSet)
router.register(r'lessons', LessonViewSet)
router.register(r'assignments', AssignmentViewSet)



urlpatterns = [
    path('', include(router.urls)),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('auth/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('courses/', CourseListAPIView.as_view(), name='course-list'),
    path('courses/<int:pk>/', CourseDetailAPIView.as_view(), name='course-detail'),
    path('reviews/', ReviewListAPIView.as_view(), name='review-list'),
    path('exams/', ExaExamListAPIView.as_view(), name='exam-list'),
]

