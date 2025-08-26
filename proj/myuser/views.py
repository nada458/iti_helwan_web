from django.shortcuts import render
from django.http import HttpResponse

def Login(request):
    return HttpResponse('<h1>login page</h1>')

def Logout(request):
    return HttpResponse('<h1>Logout page</h1>')

def register(request):
    return HttpResponse('<h1>register page</h1>')
