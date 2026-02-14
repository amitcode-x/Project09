from django.shortcuts import render

# Create your views here.
from app.models import *
from django.http import HttpResponse

from app.forms import *


def insert_topic_mf(request):
    TMFO = TopicModelForm
    d = {'TMFO': TMFO}
    if request.method == 'POST':
        TOMFO = TopicModelForm(request.POST)
        if TOMFO.is_valid():
            TOMFO.save()
            return HttpResponse('created')
        else:
            return HttpResponse('invalid')
    return render(request,'insert_topic_mf.html',d)