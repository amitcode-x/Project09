from django.db import models
from django.core.validators import RegexValidator
from django.forms import ValidationError

# Create your models here.


def check_for_m(value):
    
    if value.lower()[0] =='m':
        raise ValidationError('stated with m')     


class Topic(models.Model):
    topic_name = models.CharField(max_length=100, primary_key=True)
    name = models.CharField(validators=[check_for_m])
    email= models.EmailField()
    mobile = models.CharField(max_length=10, validators=[RegexValidator('[6-9]\d{9}')])       