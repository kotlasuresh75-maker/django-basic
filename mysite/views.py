#from django.http import HttpResponse
from django.shortcuts import render
from .models import Employee

def home(request):
    employees = Employee.objects.all()
   
    return render(request, 'home.html', context)