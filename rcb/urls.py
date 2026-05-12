from django.urls import path
from rcb.views import *
app_name='anything'
urlpatterns=[
    path('Captain/',Captain,name='Captain'),
    path('Vice_Captain/',Vice_Captain,name='Vice_Captain'),
]