from django.shortcuts import render,redirect
from .models import *    #( TaskModel,HistoryTaskModel )
# Create your views here.

def home(request):
    d=TaskModel.objects.all()
    return render(request,'home.html',{'k':d})

def add_task(request):
    if request.method=='POST':
        a=request.POST['title']
        b=request.POST['desc']
        c=request.POST['deadline']
        TaskModel.objects.create(name=a,desc=b,deadline=c)
        return redirect('home')
    return render(request,'add.html')

def update_task(request,id):
    a=TaskModel.objects.get(id=id)
    if request.method=='POST':
        a.name=request.POST['title']
        a.desc=request.POST['desc']
        a.deadline=request.POST['deadline']
        a.save()
        return redirect('home')
    return render(request,'update.html',{'d':a})

def delete_task(request,id):
    a=TaskModel.objects.get(id=id)
    b=HistoryTaskModel.objects.create(name=a.name,desc=a.desc,deadline=a.deadline)
    b.save()
    a.delete()
    return redirect('home')    

def task_desc(request):
    return render(request,'desc.html')

def history_read(request):
    d=HistoryTaskModel.objects.all()
    return render(request,'history.html',{'k':d})

def restore_task(request,id):
    a=HistoryTaskModel.objects.get(id=id)
    b=TaskModel.objects.create(name=a.name,desc=a.desc,deadline=a.deadline)
    b.save()
    a.delete()
    return redirect('home')  

def delete_task_history(request,id):
    HistoryTaskModel.objects.get(id=id).delete()
    return redirect('history') 


def restore_all(request):
    a=HistoryTaskModel.objects.all()
    for single_row in a:
        b=TaskModel.objects.create(name=single_row.name,desc=single_row.desc,deadline=single_row.deadline)
        b.save()
    a.delete()
    return redirect('history')

def delete_all(request):
    a=HistoryTaskModel.objects.all()
    a.delete()
    return redirect('history')


