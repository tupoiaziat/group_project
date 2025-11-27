from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from modeltranslation.admin import TranslationAdmin
from .models import User, Course, Lesson, Assignment, Exam, Review

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ['username', 'email', 'full_name', 'role', 'is_active']
    list_filter = ['role', 'is_active', 'is_staff']
    fieldsets = UserAdmin.fieldsets + (
        ('Дополнительно', {
            'fields': ('full_name', 'role', 'profile_picture', 'bio')
        }),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Дополнительно', {
            'fields': ('full_name', 'role', 'profile_picture', 'bio')
        }),
    )

@admin.register(Course)
class CourseAdmin(TranslationAdmin):
    list_display = ['course_name', 'category', 'level', 'price', 'created_by', 'is_active']

@admin.register(Lesson)
class LessonAdmin(TranslationAdmin):
    list_display = ['title', 'course', 'order']

@admin.register(Assignment)
class AssignmentAdmin(admin.ModelAdmin):
    list_display = ['title', 'course', 'due_date']

@admin.register(Exam)
class ExamAdmin(admin.ModelAdmin):
    list_display = ['title', 'course', 'passing_score', 'duration']

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['user', 'course', 'rating', 'created_at']
