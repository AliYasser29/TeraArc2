from django.shortcuts import render
from .models import Training
from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponse
from django.db import models

# Create your views here.

def home(request):
    return render(request, 'main/home.html')

def about(request):
    return render(request, 'main/about.html')

def services(request):
    return render(request, 'main/services.html')

@csrf_exempt  
def contact(request):
    return render(request, 'main/contact.html')

def trainings(request):
    query = request.GET.get('q', '')
    trainings = Training.objects.order_by('-date')
    if query:
        trainings = trainings.filter(
            models.Q(title__icontains=query) | models.Q(description__icontains=query)
        )
    return render(request, 'main/trainings.html', {'trainings': trainings, 'query': query})
