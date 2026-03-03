from django.shortcuts import render
from .models import Product

def product_list(request):

    products = Product.objects.all()
    return render(request, 'shop/list.html', {'products': products})

def product_detail(request, id):
   
    product = Product.objects.get(id=id)
    return render(request, 'shop/detail.html', {'product': product})