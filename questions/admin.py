from django.contrib import admin
from .models import SurveyModel, QuestionModel, AnswerOption, UserAnswerModel

# Register your models here.
admin.site.register(SurveyModel)
admin.site.register(QuestionModel)
admin.site.register(AnswerOption)
admin.site.register(UserAnswerModel)