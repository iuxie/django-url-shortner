from django.urls import path
from . import views

app_name = 'urlshortner'
urlpatterns = [
    path('', views.index, name='index')
]