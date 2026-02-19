from django.shortcuts import render
from core.models import SiteInfo

def index(request):
    site_info = SiteInfo.objects.first()
    return render(request, 'main/index.html', {'site_info': site_info})

