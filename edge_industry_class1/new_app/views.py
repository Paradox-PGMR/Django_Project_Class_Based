from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def index(request):
    return HttpResponse('Hello, you are now at the index page.')

def htmlPage(request):
    return render(request, 'index.html')

def data_path(request):
    return HttpResponse('Hello, you are now at the data page. Move at your own convenience.')


def htmlPage2(request):
    return render(request, 'bootstrap_practice.html')


def home(request):
    return render(request, 'home.html')