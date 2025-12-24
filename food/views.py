from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def swiggy(request):
    return render(request,'swiggy.html')
def biriyani(request):
    return HttpResponse('meghana foods')
