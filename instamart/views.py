from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def instamart(request):
    return render(request,'instamart.html')
def bodylotion(request):
    return HttpResponse('it makes body smooth')
