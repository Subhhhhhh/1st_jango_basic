from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def be_branch(request):
        return HttpResponse('<h1><marquee>BE branch</marquee></h1>')