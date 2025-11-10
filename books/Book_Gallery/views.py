from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from.models import BookPost,Register,OrderList
from .forms import BookPostForm,RegisterForm,OrderListForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404

# Create your views here.

@login_required(login_url='login')  
def addBook(request):
    if request.method == 'POST':
        form = BookPostForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home') 
    else:
        form = BookPostForm()
        return render(request, 'addbook.html', {'form': form})
    
def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.save() 
            Register.objects.create(
                user=user,
                address=form.cleaned_data.get('address'),
                phone_number=form.cleaned_data.get('phone_number'),
                about=form.cleaned_data.get('about'),
                notable_works=form.cleaned_data.get('notable_works'),
            )

            messages.success(request, "Your account has been created successfully! Please login.")
            return redirect('login')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = RegisterForm()

    return render(request, 'registration.html', {'form': form})
    

def login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            auth_login(request, user)
            return redirect('home')  
        else:
            messages.error(request, 'Invalid username or password')
            return render(request, 'login.html')

    return render(request, 'login.html')

def logout(request):
    auth_logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('home')
    
       
@login_required(login_url='login')    
def publicfeed(request): 
    query = request.GET.get('q')  
    sort = request.GET.get('sort', 'recent')  

    
    books = BookPost.objects.all()

    
    if query:
        books = books.filter(title__icontains=query)

   
    if sort == 'recent':
        books = books.order_by('-upload_time')
    else:
        books = books.order_by('title')

    return render(request, 'publicfeed.html', {'books': books, 'query': query, 'sort': sort})

def buy_book(request, book_id):
    book = get_object_or_404(BookPost, id=book_id)
    profile = get_object_or_404(Register, user=request.user)

    if request.method == 'POST':
        form = OrderListForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.buyer = request.user
            order.book = book
            order.buyer_address = profile.address 
            order.buyer_phone = profile.phone_number
            order.save()
            return redirect('orderslist')  
    else:
        
        form = OrderListForm

    return render(request, 'buy_book.html', {'form': form, 'book': book,'profile':profile})


@login_required(login_url='login')   
def orders_list(request):
    orders = OrderList.objects.filter(buyer=request.user).order_by('-order_date')
    return render(request, 'orderslist.html', {'orders': orders})
    
def user_profile(request):
    profile = get_object_or_404(Register,user=request.user)
    user_books = BookPost.objects.filter(user=request.user).order_by('-upload_time')
    return render(request, 'user_profile.html', {'profile':profile, 'user_books': user_books})

        
def home(request):
    data= BookPost.objects.all()
    return render(request,"home.html",{'data':data})