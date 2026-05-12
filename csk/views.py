from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def Captain(request):
    return HttpResponse('<h1>Ms Dhoni is the captain of CSK</h1>')
def Vice_Captain(request):
    return HttpResponse('<h1>Raina is the Vice_captain of CSK</h1>')

