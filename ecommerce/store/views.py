from django.shortcuts import render,redirect
from .models import *
from django.conf import settings
import razorpay

client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))


def home(request):
    products = Product.objects.all()
    categories = Category.objects.all()
    query = request.GET.get('q')

    if query:
        products = Product.objects.filter(name__icontains=query)

    return render(request,'home.html',{
        'products':products,
        'categories':categories
    })


def add_to_cart(request,id):
    product = Product.objects.get(id=id)
    Cart.objects.create(product=product)
    return redirect('cart')


# def cart(request):
#     items = Cart.objects.all()
#     total = sum(i.product.price * i.quantity for i in items)
#     return render(request,'cart.html',{'items':items,'total':total})

def cart(request):

    items = Cart.objects.all()

    total = sum(i.product.price * i.quantity for i in items)

    return render(request,'cart.html',{
        'items':items,
        'total':total
    })


def checkout(request):
    items = Cart.objects.all()
    total = sum(i.product.price for i in items)

    payment = client.order.create({
        "amount": total*100,
        "currency": "INR",
        "payment_capture": "1"
    })

    if request.method == "POST":
        name = request.POST['name']
        address = request.POST['address']
        pincode = request.POST['pincode']

        Order.objects.create(
            name=name,
            address=address,
            pincode=pincode,
            amount=total,
            payment_id=payment['id']
        )

        Cart.objects.all().delete()

    return render(request,'checkout.html',{
        'payment':payment,
        'total':total
    })

from django.shortcuts import render, redirect
from .models import *
from django.http import HttpResponse
from reportlab.pdfgen import canvas


def increase_qty(request, id):
    cart = Cart.objects.get(id=id)
    cart.quantity += 1
    cart.save()
    return redirect('cart')


def decrease_qty(request, id):
    cart = Cart.objects.get(id=id)

    if cart.quantity > 1:
        cart.quantity -= 1
        cart.save()
    else:
        cart.delete()

    return redirect('cart')