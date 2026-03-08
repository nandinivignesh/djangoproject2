from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path('cart/', views.cart, name='cart'),

    path('add/<int:id>/', views.add_to_cart, name='add'),

    path('increase/<int:id>/', views.increase_quantity, name='increase'),

    path('decrease/<int:id>/', views.decrease_quantity, name='decrease'),

    path('checkout/', views.checkout, name='checkout'),

    path('payment_success/', views.payment_success, name='payment_success'),

    path('invoice/', views.invoice, name='invoice'),

]