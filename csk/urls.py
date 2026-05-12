from django.urls import path
from csk.views import *
app_name='saila'
urlpatterns=[
    path('Captain/',Captain,name="Captain"),
    path('Vice_Captain/',Vice_Captain,name='Vice_Captain'),
]