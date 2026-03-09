from django.contrib.auth import login, authenticate, logout
from django.shortcuts import render, redirect

from new_app.forms import LoginRegister, UserRegister


# Create your views here.



def index(request):
    return render(request,'index.html')

def dashboard(request):
    return render(request,'dashboard.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('uname')
        password = request.POST.get('pass')
        user = authenticate(request, username = username,password=password)
        if user is not None:
            login(request,user)
            if user.is_user:
                return redirect('user_base')
        else:
            print('Invalid credentials')
    return render(request,'loginpage.html')

def user_register(request):
    form1 = LoginRegister()
    if request.method == 'POST':
        form3 = LoginRegister(request.POST)
        if form3.is_valid():
            data1 = form3.save(commit=False)
            data1.is_user = True
            data1.save()
            return redirect('login_view')
    return render(request,'user/user_register.html',{'form1':form1})


def user_logout(request):
    logout(request)
    return redirect('login_view')