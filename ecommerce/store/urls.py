from django.urls import path
from . import views

urlpatterns = [

    path('',views.home,name="home"),
    path('cart/',views.cart,name="cart"),
    path('add/<int:id>/',views.add_to_cart,name="add"),
    path('checkout/',views.checkout,name="checkout"),

    path('increase/<int:id>/',views.increase_qty,name="increase"),
path('decrease/<int:id>/',views.decrease_qty,name="decrease"),

]