from django.shortcuts import render,redirect
from.models import Product

def product_create(request):
    if request.metod=='POST':
        product_name=request.POST.get('Product_name')
        category = request.POST.get('category')
        price = request.POST.get('price')
        quantity = request.POST.get('quantity')
        Product.objects.create(product_name=product_name,category=category,price=price,quantity=quantity)
        return redirect('product_list')
    return render(request=product_create.html)


# Create your views here.
