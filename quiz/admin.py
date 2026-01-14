from django.contrib import admin
from .models import Quiz, Question, Answer

# Inline for Answers (shows inside Questions)
class AnswerInline(admin.TabularInline):
    model = Answer
    extra = 4  # 4 empty answer fields

# Inline for Questions (shows inside Quizzes)  
class QuestionInline(admin.TabularInline):
    model = Question
    inlines = [AnswerInline]  # Answers appear inside questions
    extra = 1

# Register Quiz with inline questions
@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    inlines = [QuestionInline]
    list_display = ['title', 'time_limit_minutes']

# Register Question separately
@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    inlines = [AnswerInline]
    list_display = ['text', 'quiz', 'time_limit_seconds']

# Register Answer separately (gives direct "Add Answer")
@admin.register(Answer)
class AnswerAdmin(admin.ModelAdmin):
    list_display = ['text', 'question', 'is_correct']
