from modeltranslation.translator import register, TranslationOptions
from .models import Course, Lesson, Assignment, Exam, Review

@register(Course)
class CourseTranslationOptions(TranslationOptions):
    fields = ('course_name', 'description', 'category')

@register(Lesson)
class LessonTranslationOptions(TranslationOptions):
    fields = ('title', 'content')

@register(Assignment)
class AssignmentTranslationOptions(TranslationOptions):
    fields = ('title', 'description')

@register(Exam)
class ExamTranslationOptions(TranslationOptions):
    fields = ('title',)

@register(Review)
class ReviewTranslationOptions(TranslationOptions):
    fields = ('comment',)
