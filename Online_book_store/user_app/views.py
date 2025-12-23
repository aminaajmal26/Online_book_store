from django.shortcuts import render
from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required 
from django.contrib import messages 
from admin_app.models import *
from django.http import HttpResponse


# Create your views here.
def Register_user(request):
    if request.method=="POST":
        username=request.POST['username']
        email = request.POST['email'] 
        password = request.POST['password'] 
        confirm_password = request.POST['confirm_password']  
        if password != confirm_password: 
           return render(request, 'register.html', {'error': 'Passwords do not match!'}) 
        if User.objects.filter(username=username).exists(): 
          return render(request, 'register.html', {'error': 'Username already taken!'})
        user=User.objects.create_user(username=username,email=email,password=password)
        user.save()
        return redirect(session_login)
    return render(request, 'register.html')

# creating login user

# def login_user(request):
#     if request.method == "POST":
#         username = request.POST.get('username')
#         password = request.POST.get('password')

#         user = authenticate(request, username=username, password=password)

#         if user:
#             login(request, user)

#             if user.is_superuser:
#                 return redirect('/admin/')
#             else:
#                 return redirect('dashboard1')
#         else:
#             messages.error(request, "Invalid username or password!")
#             return render(request, 'login.html')

#     return render(request, 'login.html')

# @login_required(login_url='login_user')
# def dashboard1(request):
#     return render(request,'dashboard.html')


# def logout_user(request):
#     logout(request) 
#     return redirect('login_user')


def userindex(request):
    books = Book.objects.all()
    cat = Category.objects.all()
    return render(request, 'user_index.html', {'books': books, 'cat': cat})

# session login
def session_login(request):
   if request.method == "POST":
       username = request.POST.get('username') 
       password = request.POST.get('password') 

       try:
          user=User.objects.get(username=username)

          if user.check_password(password):
            request.session['user_id'] = user.id 
            request.session['username'] = user.username 
            request.session['email'] = user.email
            response = redirect('session_dashboard') 
            response.set_cookie('username', user.username, max_age=3600)
            response.set_cookie('email', user.email, max_age=3600)
            return response 
            # redirect('session_dashboard') 
          else: 
                return HttpResponse("Invalid Password")
       except User.DoesNotExist: 
            return HttpResponse("User does not exist")
   return render(request, 'login.html')

# response=redirect('session_dashboard') 
            # return response

# def session_dashboard(request):
#     username_session = request.session.get('username') 
#     if 'username' in request.session:
#         return render(request, 'dashboard.html',{'username': username_session}) 
#     else: 
#         return redirect('session_login')
    

def session_logout(request):
    request.session.flush()
    return redirect('session_login')

def session_dashboard(request):
    username_session = request.session.get('username') 
    username_cookie=request.COOKIES.get('username')
    if 'username' in request.session:
        return render(request, 'dashboard.html',{'username': username_session,'cookie_user':username_cookie}) 
    else: 
        return redirect('session_login')