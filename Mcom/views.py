from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def mcom_branch(request):
        return HttpResponse('<h1><marquee>Mcom branch</marquee></h1>')