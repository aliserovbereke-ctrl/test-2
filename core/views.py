from django.shortcuts import render
from .models import SiteInfo

def index(request):
    site_info = SiteInfo.objects.first()  # Берём первую запись
    context = {
        'site': site_info
    }
    return render(request, 'index.html', context)
