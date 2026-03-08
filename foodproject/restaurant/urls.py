from django.urls import path
from . import views

urlpatterns = [

path('',views.home,name='home'),

path('cart/',views.cart,name='cart'),

path('increase/<int:id>/', views.increase_qty, name='increase_qty'),
path('decrease/<int:id>/', views.decrease_qty, name='decrease_qty'),

path('add-to-cart/<int:id>/',views.add_to_cart,name='add_to_cart'),

path('checkout/',views.checkout,name='checkout'),

path('search/',views.search,name='search'),

]