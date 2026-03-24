from django.shortcuts import render, redirect, get_object_or_404
from .models import Book
from .forms import BookForm

from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

# Create your views here.
# READ
def book_list(request):
    books = Book.objects.all()
    return render(request, 'myapp/book_list.html', {'books': books})

# CREATE
def book_create(request):
    form = BookForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('book_list')
    return render(request, 'myapp/book_form.html', {'form': form})

# UPDATE
def book_update(request, pk):
    book = get_object_or_404(Book, pk=pk)
    form = BookForm(request.POST or None, instance=book)
    if form.is_valid():
        form.save()
        return redirect('book_list')
    return render(request, 'myapp/book_form.html', {'form': form})

# DELETE
def book_delete(request, pk):
    book = get_object_or_404(Book, pk=pk)
    book.delete()
    return redirect('book_list')


def register(request):
    if request.method == "POST":
        username=request.POST['username']
        password1=request.POST['password1']
        password2 = request.POST['password2']

        if password1 != password2:
            messages.error(request,"password do not match")
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request,"username already exists")
            return redirect('register')

        User.objects.create_user(username=username,password=password1)
        messages.success(request,"acc created successful")
        return redirect('login')

    return render(request,'myapp/register.html')




def user_login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')   # make sure 'home' URL exists
        else:
            messages.error(request, "Invalid username or password")

    return render(request, 'myapp/login.html')


def user_logout(request):
    logout(request)
    return redirect('login')   # better to use URL name instead of hardcoded path


# ✅ Correct way to protect a view
@login_required(login_url='login')
def home(request):
    return render(request, 'myapp/home.html')


'''

# Create your views here.
def register(request):
    if request.method == "POST":
        username=request.POST['username']
        password1=request.POST['password1']
        password2 = request.POST['password2']

        if password1 != password2:
            messages.error(request,"password do not match")
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request,"username already exists")
            return redirect('register')

        User.objects.create_user(username=username,password=password1)
        messages.success(request,"acc created successful")
        return redirect('login')

    return render(request,'myapp/register.html')

def home(request):
    return render(request,'myapp/home.html')


def user_login(request):
    if request.method=="POST":
        username=request.POST.get('username')
        password = request.POST.get('password')
        user=authenticate(request,username=username,password=password)

        if user is not None:
            login(request,user)
            return redirect('home')
        else:
            messages.error(request,"invalid username or password")
    return render(request,'myapp/login.html')

def user_logout(request):
    logout(request)
    return redirect('/login/')'''


'''@login_required(login_url='/login/')'''


