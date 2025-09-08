from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def new_index(request):
    return HttpResponse('Hello, you are now at the new index page. This is separate from the original.')



# def htmlPage(request):
#     return render(request, 'index.html')

def new_data_path(request):
    return HttpResponse('Hello, you are now at the new data page. Move at your own convenience.  This is separate from the original.')