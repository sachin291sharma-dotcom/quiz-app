from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from django.views import View
from django.utils import timezone
from .models import Quiz, Question, Answer

def quiz_list(request):
    quizzes = Quiz.objects.all()
    return render(request, 'quiz/quiz_list.html', {'quizzes': quizzes})

class TakeQuizView(View):
    template_name = 'quiz/take_quiz.html'
    
    def get(self, request, quiz_id):
        quiz = get_object_or_404(Quiz, id=quiz_id)
        questions = quiz.question_set.order_by('order')
        return render(request, self.template_name, {
            'quiz': quiz,
            'questions': questions,
            'total_time': quiz.time_limit_minutes * 60
        })
    def post(self, request, quiz_id):

        quiz = get_object_or_404(Quiz, id=quiz_id)
        questions = quiz.question_set.all()
        
        score = 0
        total_questions = questions.count()
        max_score = total_questions * 10  # Calculate max score
        
        for question in questions:
            selected_answer_id = request.POST.get(f'q{question.id}')
            if selected_answer_id:
                try:
                    answer = Answer.objects.get(id=selected_answer_id)
                    if answer.is_correct and answer.question == question:
                        score += 10
                except Answer.DoesNotExist:
                    pass
                
        percentage = (score / max_score) * 100
        
        context = {
            'quiz': quiz,
            'score': score,
            'percentage': round(percentage, 2),
            'correct': score // 10,
            'total': total_questions,
            'max_score': max_score,  # ADD THIS LINE
        }
        return render(request, 'quiz/results.html', context)
    