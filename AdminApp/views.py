from django.shortcuts import render,redirect
from AdminApp.models import CategoryDb,ProductDb
from django.utils.datastructures import MultiValueDictKeyError
from django.core.files.storage import FileSystemStorage
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login
from WebApp.models import ContactDb


# Create your views here.

def dashboard(request):

    category = CategoryDb.objects.count()   # sending count to show in dashboard
    products = ProductDb.objects.count()
    return render(request,"dashboard.html",{"category":category,"products":products})

def add_category(request):
    return render(request,"add_category.html")

def save_category(request):
    if request.method == "POST":
        category = request.POST.get("category")
        des = request.POST.get("description")
        img = request.FILES.get("image")

        obj = CategoryDb(Category_name=category,Description=des,Image=img)
        obj.save()

    return redirect(add_category)

def display_category(request):
    category_data = CategoryDb.objects.all()

    return render(request,"display_category.html",{"category_data":category_data})

def edit_category(request,category_id):

    category_data = CategoryDb.objects.get(id=category_id)
    return render(request,"edit_category.html",{"category_data":category_data})

def update_category(request,category_id):

    if request.method == "POST":
        category = request.POST.get("category")
        des = request.POST.get("description")
        try:
            img = request.FILES['image']
            fs = FileSystemStorage()
            file = fs.save(img.name,img)

        except MultiValueDictKeyError:
            file = CategoryDb.objects.get(id=category_id).Image

        CategoryDb.objects.filter(id=category_id).update(Category_name=category,Description=des,Image=file)

    return redirect(display_category)

def delete_category(request,category_id):

    obj = CategoryDb.objects.filter(id=category_id)
    obj.delete()

    return redirect(display_category)

#***********************************************************************************************************************************************

def add_product(request):

    category = CategoryDb.objects.all()

    return render(request,"add_product.html",{"category":category})

def save_product(request):

    if request.method=="POST":

        category=request.POST.get("category")
        prdct = request.POST.get("product")
        price = request.POST.get("price")
        brand = request.POST.get("brand")
        short_des = request.POST.get("short-description")
        detailed_des = request.POST.get("detailed-description")
        image1 = request.FILES.get("image1")
        image2 = request.FILES.get("image2")
        image3 = request.FILES.get("image3")

        obj = ProductDb(CategoryName=category,Product_name=prdct,Price=price,Brand=brand,Short_description=short_des,Detailed_description=detailed_des,Image1=image1,Image2=image2,Image3=image3)
        obj.save()
    return redirect(add_product)





def display_products(request):

     product_data = ProductDb.objects.all()
     return render(request,"display_products.html",{"product_data":product_data})


def edit_product(request,product_id):

    product_data = ProductDb.objects.get(id=product_id)
    category = CategoryDb.objects.all()
    return render(request,"edit_product.html",{"product_data":product_data,"category":category})

def update_product(request,product_id):

    if request.method=="POST":
        category = request.POST.get("category")
        prdct = request.POST.get("product")
        price = request.POST.get("price")
        brand = request.POST.get("brand")
        short_des = request.POST.get("short-description")
        detailed_des = request.POST.get("detailed-description")



        try:
            img1 = request.FILES['image1']
            fs = FileSystemStorage()
            file1 = fs.save(img1.name,img1)

        except MultiValueDictKeyError:

            file1 = ProductDb.objects.get(id=product_id).Image1

        try:
            img2 = request.FILES['image2']
            fs = FileSystemStorage()
            file2 = fs.save(img2.name, img2)


        except MultiValueDictKeyError:
                file2 = ProductDb.objects.get(id=product_id).Image2


        try:
            img3 = request.FILES['image3']
            fs = FileSystemStorage()
            file3 = fs.save(img3.name, img3)

        except MultiValueDictKeyError:
            file3 = ProductDb.objects.get(id=product_id).Image3

        ProductDb.objects.filter(id=product_id).update(CategoryName=category, Product_name=prdct, Price=price,
                                                       Brand=brand, Short_description=short_des,
                                                       Detailed_description=detailed_des, Image1=file1, Image2=file2,
                                                       Image3=file3)

    return redirect(display_products)

def delete_product(request,product_id):

    data = ProductDb.objects.get(id=product_id)
    data.delete()

    return redirect(display_products)

#***************************************************************************

def admin_login_page(request):

    return render(request,"admin_login_page.html")

def admin_login(request):

    if request.method == "POST":

        uname = request.POST.get("username")
        pwd = request.POST.get("pass")

        if User.objects.filter(username__contains=uname).exists():

            data = authenticate(username=uname,password=pwd)

            if data is not None :

                login(request,data)

                request.session['username'] = uname
                request.session['password'] = pwd

                return redirect (dashboard)
            else:
                return redirect(admin_login_page)

        else :
            return redirect(admin_login_page)

def admin_logout(request):
    del request.session['username']
    del request.session['password']
    return redirect(admin_login_page)

def user_messages(request):
    message = ContactDb.objects.all()
    return render(request,"user_messages.html",{"message":message})

def delete_user_message(request,msg_id):
    obj= ContactDb.objects.get(id=msg_id)
    obj.delete()
    return redirect("user_messages")


