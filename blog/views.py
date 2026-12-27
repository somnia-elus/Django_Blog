from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return HttpResponse("<h1>Добро пожаловать в Django-блог!</h1>")



