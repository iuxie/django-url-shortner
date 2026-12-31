from django.db.models import F
from django.shortcuts import render, get_object_or_404, redirect
from .models import Url
from django.views import generic

class IndexListView(generic.ListView):
    template_name = 'urlshortener/index.html'
    context_object_name = 'urls_list'

    def get_queryset(self):
        return Url.objects.filter().order_by('access_count')[:5]

def redirect_url(request, short_code):
    url = get_object_or_404(Url, short_code=short_code)
    url.access_count = F('access_count') + 1
    url.save(update_fields=['access_count'])
    return redirect(url.original_url)

def generate_url(request):
    pass