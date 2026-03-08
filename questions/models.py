
from django.db import models
from django.contrib.auth.models import User


class SurveyModel(models.Model):
    title= models.CharField(max_length=255, verbose_name= 'Название опроса')
    author= models.ForeignKey(User,on_delete=models.CASCADE, verbose_name= "Автор опроса")
    created_at= models.DateTimeField(auto_now_add=True,verbose_name='Дата и время создания')

class QuestionModel(models.Model):
    survey=models.ForeignKey(SurveyModel,on_delete=models.CASCADE)
    text=models.CharField(max_length=255)
    order=models.PositiveIntegerField()
    class Meta:
        ordering=['order']



class AnswerOption(models.Model):
    question=models.ForeignKey(QuestionModel, on_delete=models.CASCADE)
    text=models.CharField(max_length=255)
    order=models.PositiveIntegerField()
    class Meta:
        ordering=['order']


class UserAnswerModel(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    survey=models.ForeignKey(SurveyModel,on_delete=models.CASCADE)
    question=models.ForeignKey(QuestionModel,on_delete=models.CASCADE)
    answer_option=models.ForeignKey(AnswerOption,on_delete=models.CASCADE)
    created_at=models.DateTimeField(auto_now_add=True,verbose_name='Дата и время ответа')
    class Meta:
        unique_together = ("user", "question")