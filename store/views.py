from django.shortcuts import render,redirect
from .models import Product,Category
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .forms import SignUpForm
from django import forms 
# Create your views here.

def category(request, foo):
    foo = foo.replace('-',' ')
    try:
        category = Category.objects.get(name=foo)
        products = product.objects.filter(category=category)
        return render(request, 'category.html',{'products':products, 'category':category})
    except:
        messages.success(request,('That category does not it ' ))
        return redirect('home')

def product(request,pk):
    product = Product.objects.get(id=pk)
    return render(request,'product.html',{'product': product})

def home(request):
    products = Product.objects.all()
    return render(request,'home.html',{'products': products})

def about(request):
    return render(request,'about.html')

def login_user(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password )
        if user is not None:
            login(request, user)
            messages.success(request, ("You have been logged"))
            return redirect('home')
        else:
            messages.success(request, ("There was an Error,"))
            return redirect("login")
    else:
        return render(request, 'login.html' , {})
    
    

def logout_user(request):
    logout(request)
    messages.success(request, ("You have been logged out...."))
    return redirect('home')


def register_user(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            # Save user
            user = form.save()

            # Get credentials to log the user in
            username = form.cleaned_data.get('username')
            raw_password = form.cleaned_data.get('password1')

            # Authenticate and login
            user = authenticate(username=username, password=raw_password)
            if user is not None:
                login(request, user)
                messages.success(request, "You have registered successfully!")
                return redirect('home')  # Make sure 'home' is defined in urls.py
            else:
                messages.error(request, "Authentication failed. Please login manually.")
                return redirect('login')  # Optional fallback
        else:
            messages.error(request, "There was an error with your form. Please try again.")
    else:
        form = SignUpForm()

    return render(request, 'register.html', {'form': form})