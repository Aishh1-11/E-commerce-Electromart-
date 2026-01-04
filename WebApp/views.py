from django.shortcuts import render,redirect
from AdminApp.models import CategoryDb,ProductDb
from WebApp.models import *
# Create your views here.

def home(request):
    categories = CategoryDb.objects.all()

    return render(request,"home.html",{"categories":categories})

def about(request):
    categories = CategoryDb.objects.all()
    return render(request,"about.html",{"categories":categories})

def contact(request):
    categories = CategoryDb.objects.all()
    return render(request,"contact.html",{"categories":categories})

def products(request):
    products = ProductDb.objects.all()
    categories = CategoryDb.objects.all()
    return render(request,"products.html",{"products":products,"categories":categories})

def filtered_products(request,cat_name):
    products = ProductDb.objects.filter(CategoryName=cat_name)
    categories = CategoryDb.objects.all()
    return render(request,"filtered_products.html",{"products":products,"categories":categories})

def single_product(request,prdct_id):
    product = ProductDb.objects.get(id=prdct_id)
    categories = CategoryDb.objects.all()
    return render(request,"single_product.html",{"product":product,"categories":categories})

def signin_signup(request):
    return render(request,"signin_signup.html")

def save_registration(request):

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")
        email = request.POST.get("email")

        if UserDb.objects.filter(Username=username).exists():
            # alert
            return redirect(signin_signup)

        elif UserDb.objects.filter(Email=email).exists():
            return redirect(signin_signup)

        else:

            obj = UserDb(Username=username, Password=password, Confirm_password=confirm_password, Email=email)
            obj.save()
    return redirect(signin_signup)

def user_login(request):

    if request.method == "POST":
        uname= request.POST.get("username")
        pwd = request.POST.get("password")

        if UserDb.objects.filter(Username=uname,Password=pwd).exists():
            request.session["Username"] = uname
            request.session["Password"] = pwd

            return redirect(home)


        else:
            return redirect(signin_signup)
    else:
        return redirect(signin_signup)


def user_logout(request):

    del request.session["Username"]
    del request.session["Password"]

    return redirect("home")


def user_contact_request(request):

    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        phn = request.POST.get("phone")
        subject = request.POST.get("subject")
        msg = request.POST.get("message")

        ContactDb.objects.create(Name=name,Email=email,Phone=phn,Subject=subject,Message=msg)

    return redirect("contact")

def help_page(request):
    categories = CategoryDb.objects.all()

    return render(request,"help.html",{"categories":categories})

def support(request):
    categories = CategoryDb.objects.all()
    return render(request,"support.html",{"categories":categories})

def cart_page(request):
    categories = CategoryDb.objects.all()

    return render(request,'cart_page.html',{"categories":categories})

def checkout(request):
    categories = CategoryDb.objects.all()

    return render(request,"checkout.html",{"categories":categories})





