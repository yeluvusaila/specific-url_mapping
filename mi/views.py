from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def Captain(request):
    return HttpResponse('<h1>Rohith Sharma is the captain of MI</h1>')
def Vice_Captain(request):
    return HttpResponse('<h1>Hardik Pandyan is the captain of MI</h1>')


