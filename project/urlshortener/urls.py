from django.urls import path
from . import views

app_name = 'urlshortener'
urlpatterns = [
    path('', views.IndexListView.as_view(), name='index'),
    path('<str:short_code>/', views.redirect_url, name='redirect')
]