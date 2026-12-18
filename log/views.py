from django.shortcuts import render,redirect
from django.contrib.auth.models import auth,User

# Create your views here.
def login(request):
    if request.method == 'POST':
        username = request.POST['u_name']
        password = request.POST['pwd']
        user = auth.authenticate(username=username,password=password)
        if user is not None:
            auth.login(request,user)
            print('success')
            return redirect('/')
        else:
            print('invalid')
            return redirect('login')
    return render(request,'login.html')

def home(request):
    return render(request,'home.html')

def register(request):
    if request.method == 'POST':
        username = request.POST['u_name']
        first_name = request.POST['f_name']  
        last_name = request.POST['l_name']
        email = request.POST['email']
        password1 = request.POST['pwd'] 
        password2 = request.POST['c_pwd'] 
        if User.objects.filter(username=username).exists():
            print('username taken')
        elif User.objects.filter(email=email).exists():
            print('password taken')
        else :
            if password1 == password2:
                user = User.objects.create_user(username=username,password=password1,email=email,first_name=first_name,last_name=last_name)
                user.save()
                print('user created')
                return redirect('login')
            else:
                return render(request,'register.html')
    return render(request,'register.html')

def logout(request):
    auth.logout(request)
    return render(request,'home.html')