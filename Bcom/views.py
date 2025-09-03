from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def bcom_branch(request):
        return HttpResponse('<h1><marquee>Bcom branch</marquee></h1>')