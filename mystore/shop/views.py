# from django.shortcuts import render, redirect
# from .models import Product, Category, Cart, Order
# from django.http import HttpResponse
# from reportlab.pdfgen import canvas


# # ---------------- HOME PAGE ----------------

# def home(request):

#     products = Product.objects.all()
#     categories = Category.objects.all()

#     query = request.GET.get('q')

#     if query:
#         products = Product.objects.filter(name__icontains=query)

#     category_id = request.GET.get('category')

#     if category_id:
#         products = Product.objects.filter(category_id=category_id)

#     context = {
#         'products': products,
#         'categories': categories
#     }

#     return render(request,'home.html',context)


# # ---------------- ADD TO CART ----------------

# def add_to_cart(request,id):

#     product = Product.objects.get(id=id)

#     cart_item, created = Cart.objects.get_or_create(product=product)

#     if not created:
#         cart_item.quantity += 1
#         cart_item.save()

#     return redirect('cart')


# # ---------------- CART PAGE ----------------

# def cart(request):

#     items = Cart.objects.all()

#     total = 0

#     for item in items:
#         total += item.product.price * item.quantity

#     context = {
#         'items': items,
#         'total': total
#     }

#     return render(request,'cart.html',context)


# # ---------------- INCREASE QUANTITY ----------------

# def increase_quantity(request,id):

#     cart = Cart.objects.get(id=id)

#     cart.quantity += 1
#     cart.save()

#     return redirect('cart')


# # ---------------- DECREASE QUANTITY ----------------

# def decrease_quantity(request,id):

#     cart = Cart.objects.get(id=id)

#     if cart.quantity > 1:
#         cart.quantity -= 1
#         cart.save()
#     else:
#         cart.delete()

#     return redirect('cart')


# # ---------------- CHECKOUT PAGE ----------------

# def checkout(request):

#     items = Cart.objects.all()

#     total = 0

#     for item in items:
#         total += item.product.price * item.quantity

#     if request.method == "POST":

#         name = request.POST['name']
#         address = request.POST['address']
#         pincode = request.POST['pincode']

#         Order.objects.create(
#             name=name,
#             address=address,
#             pincode=pincode,
#             total_amount=total
#         )

#         return redirect('invoice')

#     context = {
#         'items': items,
#         'total': total
#     }

#     return render(request,'checkout.html',context)


# # ---------------- GST INVOICE PDF ----------------

# def invoice(request):

#     items = Cart.objects.all()

#     response = HttpResponse(content_type='application/pdf')
#     response['Content-Disposition'] = 'attachment; filename="invoice.pdf"'

#     p = canvas.Canvas(response)

#     y = 800

#     p.drawString(250, y, "GST INVOICE")

#     y -= 40

#     total = 0

#     for item in items:

#         subtotal = item.product.price * item.quantity

#         p.drawString(100,y,item.product.name)
#         p.drawString(300,y,str(item.quantity))
#         p.drawString(400,y,str(subtotal))

#         total += subtotal

#         y -= 20

#     gst = total * 0.18
#     grand_total = total + gst

#     y -= 20

#     p.drawString(100,y,f"Subtotal : {total}")
#     p.drawString(100,y-20,f"GST (18%) : {gst}")
#     p.drawString(100,y-40,f"Grand Total : {grand_total}")

#     p.save()

#     Cart.objects.all().delete()

#     return response


from django.shortcuts import render, redirect
from django.conf import settings
from django.http import HttpResponse
from .models import Product, Category, Cart, Order

import razorpay
from reportlab.pdfgen import canvas


# Razorpay client
client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))


# ---------------- HOME PAGE ----------------
def home(request):
    return render(request, 'home.html')

def home(request):

    products = Product.objects.all()
    categories = Category.objects.all()

    query = request.GET.get('q')
    category_id = request.GET.get('category')

    if query:
        products = Product.objects.filter(name__icontains=query)

    if category_id:
        products = Product.objects.filter(category_id=category_id)

    context = {
        'products': products,
        'categories': categories
    }

    return render(request, 'home.html', context)


# ---------------- ADD TO CART ----------------

def add_to_cart(request, id):

    product = Product.objects.get(id=id)

    cart_item, created = Cart.objects.get_or_create(product=product)

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect('cart')


# ---------------- CART PAGE ----------------

def cart(request):

    items = Cart.objects.all()

    total = sum(item.product.price * item.quantity for item in items)

    context = {
        'items': items,
        'total': total
    }

    return render(request, 'cart.html', context)


# ---------------- INCREASE QUANTITY ----------------

def increase_quantity(request, id):

    cart = Cart.objects.get(id=id)

    cart.quantity += 1
    cart.save()

    return redirect('cart')


# ---------------- DECREASE QUANTITY ----------------

def decrease_quantity(request, id):

    cart = Cart.objects.get(id=id)

    if cart.quantity > 1:
        cart.quantity -= 1
        cart.save()
    else:
        cart.delete()

    return redirect('cart')


# ---------------- CHECKOUT ----------------

def checkout(request):

    items = Cart.objects.all()

    total = sum(item.product.price * item.quantity for item in items)

    order = client.order.create({
        "amount": total * 100,
        "currency": "INR",
        "payment_capture": "1"
    })

    context = {
        'items': items,
        'total': total,
        'razorpay_order_id': order['id'],
        'razorpay_key': settings.RAZORPAY_KEY_ID
    }

    return render(request, 'checkout.html', context)


# ---------------- PAYMENT SUCCESS ----------------

def payment_success(request):

    items = Cart.objects.all()

    total = sum(item.product.price * item.quantity for item in items)

    Order.objects.create(
        name="Customer",
        address="Address",
        pincode="000000",
        total_amount=total
    )

    return redirect('invoice')


# ---------------- GST INVOICE PDF ----------------

def invoice(request):

    items = Cart.objects.all()

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="invoice.pdf"'

    p = canvas.Canvas(response)

    y = 800

    p.drawString(250, y, "GST INVOICE")

    y -= 40

    total = 0

    for item in items:

        subtotal = item.product.price * item.quantity

        p.drawString(100, y, item.product.name)
        p.drawString(300, y, str(item.quantity))
        p.drawString(400, y, str(subtotal))

        total += subtotal

        y -= 20

    gst = total * 0.18
    grand_total = total + gst

    y -= 20

    p.drawString(100, y, f"Subtotal : {total}")
    p.drawString(100, y-20, f"GST (18%) : {gst}")
    p.drawString(100, y-40, f"Grand Total : {grand_total}")

    p.save()

    # clear cart
    Cart.objects.all().delete()

    return response