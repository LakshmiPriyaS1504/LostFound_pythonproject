from django.shortcuts import render,redirect,get_object_or_404
from .forms import ItemForm
from .models import Item
from django.contrib.auth.forms import UserCreationForm
from django.http import HttpResponse
# Create your views here.
def home(request):
    return render(request,'home.html')

def add_item(request):
    if request.method=='POST':
        form=ItemForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/items')
        
    else:
        form=ItemForm()
    
    return render(request,'add_item.html',{'form':form})

def view_item(request):
    items=Item.objects.all()
    return render(request,'view_item.html',{'items':items})

def update_item(request,id):
    item=get_object_or_404(Item,id=id)
    if request.method=='POST':
        form=ItemForm(request.POST,instance=item)
        if form.is_valid():
            form.save()
            return redirect('/items')
    else:
        form=ItemForm(instance=item)
    return render(request,'add_item.html',{'form':form})

def delete_item(request,id):
    item=get_object_or_404(Item,id=id)
    if request.method=='POST':
        item.delete()
        return redirect('/items')
    return render(request,'delete.html',{'item':item})


def register(request):
    if request.method=="POST":
        form=UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form=UserCreationForm()
    return render(request,'register.html',{'form':form})

def set_session(request):
    if request.user.is_authenticated:
        request.session['username']=request.user.username
    else:
        request.session['username']='Guest'
    return HttpResponse('session created')

def get_session(request):
    name=request.session.get('username','Guest')
    return HttpResponse(f"Hello {name}")

def delete_session(request):
    request.session.flush()
    return HttpResponse("session deleted")

def set_cookie(request):
    response=HttpResponse("cookies set")
    if request.user.is_authenticated:
        response.set_cookie('username',request.user.username,max_age=3600)
    else:
         response.set_cookie('username','Guest',max_age=3600)
    return response

def get_cookie(request):
    username=request.COOKIES.get('username','Guest')
    return HttpResponse(f"hello {username}")

def delete_cookie(request):
    response= HttpResponse("cookie deleted")
    response.delete_cookie('username')
    return response