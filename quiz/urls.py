from django.urls import path
from . import views
from django.shortcuts import redirect
urlpatterns = [
    path('', views.quiz_list, name='quiz_list'),
    path('quiz/<int:quiz_id>/', views.TakeQuizView.as_view(), name='take_quiz'),
    path('math/', lambda request: redirect('take_quiz', 1), name='math_quiz'),      # Quiz ID 1
    path('gk/', lambda request: redirect('take_quiz', 2), name='gk_quiz'),         # Quiz ID 2
]

