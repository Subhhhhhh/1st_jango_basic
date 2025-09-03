from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def mtech_branch(request):
        return HttpResponse('<h1><marquee>MTech branch</marquee></h1>')