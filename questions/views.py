from rest_framework.views import APIView
from rest_framework.response import Response
from .models import QuestionModel, AnswerOption, UserAnswerModel
# Create your views here.

class SurveyView(APIView):
    def get(self, request, survey_id):
        user = request.user
        answered = UserAnswerModel.objects.filter(user=user,survey_id=survey_id).values_list("question_id", flat=True)
        question = QuestionModel.objects.filter(survey_id=survey_id).exclude(id__in=answered).first()
        if not question:
            return Response({"message": "Опрос окончен !"})
        options = AnswerOption.objects.filter(question=question)
        return Response({
            "question_id": question.id,
            "question": question.text,
            "options": [{"id": o.id, "text": o.text} for o in options]
        })
    def post(self, request, survey_id):
        UserAnswerModel.objects.create(
            user=request.user,
            survey_id=survey_id,
            question_id=request.data.get("question_id"),
            answer_option_id=request.data.get("option_id")
        )
        return Response({"status": "Ответ сохранен"})