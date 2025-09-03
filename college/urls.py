"""
URL configuration for college project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from BCA.views import bca_branch
from Bcom.views import bcom_branch
from BE.views import be_branch
from BTech.views import btech_branch
from MBA.views import mba_branch
from MCA.views import mca_branch
from Mcom.views import mcom_branch
from MTech.views import mtech_branch
urlpatterns = [
    path('admin/', admin.site.urls),
    path('bca_branch/',bca_branch,name='bca_branch'),
    path('bcom_branch/',bcom_branch,name='bcom_branch'),
    path('be_branch/',be_branch,name='be_branch'),
    path('btech_branch/',btech_branch,name='btech_branch'),
    path('mba_branch/',mba_branch,name='mba_branch'),
    path('mca_branch/',mca_branch,name='mca_branch'),
    path('mcom_branch/',mcom_branch,name='mcom_branch'),
    path('mtech_branch/',mtech_branch,name='mtech_branch'),
]
