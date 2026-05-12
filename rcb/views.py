from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def Captain(request):
    return HttpResponse('<h1>Virat Kohli is the captain of RCB</h1>')
def Vice_Captain(request):
    return HttpResponse('<h1>Bhuvi is the Vice captain of RCB</h1>')
