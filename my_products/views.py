from django.shortcuts import render, redirect, get_object_or_404
from .models import Product

def product_update(request, pk):
    product = get_object_or_404(Product, pk=pk)
    
    if request.method == 'POST':
        product.product_name = request.POST.get('product_name')
        product.category = request.POST.get('category')
        product.price = request.POST.get('price')
        product.quantity = request.POST.get('quantity')
        product.save()
        return redirect('product_list')
        
    return render(request, 'product_update.html', {'product': product})   
from django.shortcuts import get_object_or_404, redirect
from .models import Product

def product_delete(request, id):

    product = get_object_or_404(Product, id=id)

    if request.method == 'POST':
        product.delete()
        return redirect('product_list')
