from django.shortcuts import render
from .models import Url
from django.views import generic

class IndexListView(generic.ListView):
    template_name = 'urlshortener/index.html'
    context_object_name = 'urls_list'

    def get_queryset(self):
        return Url.objects.filter().order_by('access_count')[:5]

def redirect_url(request, short_code):
    pass

def generate_url(request):
    pass