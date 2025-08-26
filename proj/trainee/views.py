from django.shortcuts import render ,redirect

from django.http import HttpResponse,HttpResponseRedirect
from .models import Trainee
from .models import Track

def trainee(request):
    context = {}
    context['trainees'] = Trainee.getalltrainees().order_by('id')
    return render(request, 'trainee/list.html', context)


def gettraineebyid(request,id):
    return HttpResponse(f'<h1>hi from gettraineebyid{id}</h1>')

def updatetrainee(request, id):
    trainee=Trainee.gettraineebyid(id)
    context={'trainee':trainee}
    context['tracks']=Track.getalltracks()
    if request.method == 'POST':
        trainee.name=request.POST['trname']
        trainee.email=request.POST['tremail']
        trainee.trackid=Track.gettrackbyid(request.POST['trtrack'])
        if request.FILES.get('trimage'):
            trainee.image=request.FILES['trimage']
        trainee.save()
        return HttpResponseRedirect('/trainee/')

    return render(request, 'trainee/update.html' , context)

def inserttrainee(request):
    print(request.POST)
    context={}
    context['tracks']=Track.getalltracks()
    if request.method == 'POST':
        name=request.POST['trname']
        email=request.POST['tremail']
        image=request.FILES['trimage']
        trackid=request.FILES['trtrack']
        Trainee.objects.create(name=request.POST['trname'],email=request.POST['tremail'],image=request.FILES['trimage'],trackid=Track.gettrackbyid(request.POST['trtrack']))
        return redirect('trainee')
    return render(request,'trainee/insert.html',context)


def deletetrainee(request,id):
    Trainee.objects.filter(id=id).update(status=False)
    return HttpResponseRedirect('/trainee/')
