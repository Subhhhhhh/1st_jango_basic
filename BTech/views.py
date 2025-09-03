from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def btech_branch(request):
        return HttpResponse('<h1><marquee>BTech branch</marquee></h1>')