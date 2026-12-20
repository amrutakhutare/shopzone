
from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from .forms import RegisterForm
from products.models import Product,Category 
import logging


logger = logging.getLogger(__name__)

def home(request):
    products=Product.objects.all()
    categories=Category.objects.all()

    print("TOTAL PRODUCTS:", products.count())
    print("TOTAL CATEGORIES:", categories.count())

    try:
        return render( 
            request,'accounts/home.html',{
                'products':products,
                'categories':categories
            })
    except Exception:
        logger.exception("ERROR WHILE LOADING SHOPZONE HOMEPAGE")
        raise

def register(request):

    if request.method == 'POST':

        form = RegisterForm(request.POST)

        if form.is_valid():

            form.save()

            return render(
                request,
                'accounts/register.html',
                {
                    'form': RegisterForm(),
                    'success': True
                }
            )

    else:

        form = RegisterForm()

    return render(
        request,
        'accounts/register.html',
        {'form': form}
    )

# for login and logout 


def user_login(request):

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')

    else:
        form = AuthenticationForm()

    return render(request, 'accounts/login.html', {'form': form})


def user_logout(request):
    if request.method=='POST':
        logout(request)
    return redirect('login')

# profile view

@login_required
def profile(request):

    if request.method == 'POST':
        request.user.first_name = request.POST.get('first_name', '').strip()
        request.user.last_name = request.POST.get('last_name', '').strip()
        request.user.email = request.POST.get('email', '').strip()

        request.user.save()

        return redirect('profile')

    return render(request, 'accounts/profile.html')
