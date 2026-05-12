from django.urls import path
from mi.views import *
app_name='something'
urlpatterns=[
    path('Captain/',Captain,name='Captain'),
    path('Vice_Captain/',Vice_Captain,name='Vice_Captain')
]