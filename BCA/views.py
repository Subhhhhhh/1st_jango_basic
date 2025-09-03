from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def bca_branch(request):
        return HttpResponse('<h1><marquee>BCA branch</marquee></h1>')