from django.shortcuts import render,redirect
from .models import FoodItem

def home(request):

    foods = FoodItem.objects.all()

    return render(request,'home.html',{
        'foods':foods
    })


def add_to_cart(request,id):

    cart = request.session.get('cart',{})

    if str(id) in cart:
        cart[str(id)] += 1
    else:
        cart[str(id)] = 1

    request.session['cart'] = cart

    return redirect('cart')


def cart(request):

    cart = request.session.get('cart',{})

    foods = []
    total = 0

    for id,qty in cart.items():

        food = FoodItem.objects.get(id=id)

        food.qty = qty
        food.subtotal = food.price * qty

        total += food.subtotal

        foods.append(food)

    return render(request,'cart.html',{
        'foods':foods,
        'total':total
    })


# def checkout(request):

#     return render(request,'checkout.html')

from django.conf import settings
from django.shortcuts import render

def checkout(request):

    amount = 50000  # 500 rupees (Razorpay uses paise)

    context = {
        "razorpay_key": settings.RAZORPAY_KEY_ID,
        "amount": amount
    }

    return render(request,"checkout.html",context)

def search(request):

    query = request.GET.get('q')

    foods = FoodItem.objects.filter(name__icontains=query)

    return render(request,'home.html',{
        'foods':foods
    })

def increase_qty(request,id):

    cart = request.session.get('cart',{})

    cart[str(id)] += 1

    request.session['cart'] = cart

    return redirect('cart')


def decrease_qty(request,id):

    cart = request.session.get('cart',{})

    if cart[str(id)] > 1:
        cart[str(id)] -= 1
    else:
        del cart[str(id)]

    request.session['cart'] = cart

    return redirect('cart')