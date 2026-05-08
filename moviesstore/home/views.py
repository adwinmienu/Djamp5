from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def index(request):
    template_data = {}
    template_data['title'] = "Movies Store | HOME"
    return render(request, 'home/index.html', {'template_data': template_data})

def about(request):
    template_data = {}
    template_data['title'] = "Movies Store | ABOUT"
    return render(request, 'home/about.html', {'template_data': template_data})

def gbemi(request):
    return HttpResponse("Hemor, OGBEMI oye onu!!")