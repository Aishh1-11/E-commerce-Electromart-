from django.urls import path
from WebApp import views

urlpatterns = [

    path("home/",views.home,name="home"),
    path("about/",views.about,name="about"),
    path("contact/",views.contact,name="contact"),
    path("products/",views.products,name="products"),
    path("filtered_products/<cat_name>/",views.filtered_products,name="filtered_products"),
    path("single/<int:prdct_id>/",views.single_product,name="single"),

    path("signin_signup/",views.signin_signup,name="signin_signup"),
    path("save_registration/",views.save_registration,name="save_registration"),
    path("user_login/",views.user_login,name="user_login"),
    path("user_logout/",views.user_logout,name="user_logout"),
    path("user_contact_request/",views.user_contact_request,name="user_contact_request"),
    path("help/",views.help_page,name="help"),
    path("support/",views.support,name="support"),
    path("cart_page/",views.cart_page,name="cart_page"),
    path("checkout/",views.checkout,name="checkout"),




]
