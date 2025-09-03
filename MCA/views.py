from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def mca_branch(request):
        return HttpResponse('<h1><marquee>MCA branch</marquee></h1>')