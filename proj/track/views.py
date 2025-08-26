from django.shortcuts import render
from django.http import HttpResponse
from .models import Track

# def track(request):
#     context = {}
#     context['tracks'] = Track.objects.all()
#     return render(request, 'track/list.html', context)
def track(request):
    
    tracks=[[1,'Django'],[2,'Flask'],[3,'Dovops'],[4,'Python']]
    return render(request,'track/list.html',context={'tracks':tracks})

def gettrackbyid(request,id):
    return HttpResponse(f'<h1>hi from gettrackbyid{id}</h1>')

def updatetrack(request, id):
    return HttpResponse(f'<h1>hi from updatetrack {id}</h1>')

def inserttrack(request):
    return render(request, 'track/insert.html' )

def deletetrack(request,id):
    return HttpResponse(f'<h1>hi from deletetrack{id}</h1>')
