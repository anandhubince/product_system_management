from django.shortcuts import get_object_or_404, redirect
from .models import Product

def delete_product(request, id):

    product = get_object_or_404(Product, id=id)

    if request.method == 'POST':
        product.delete()
        return redirect('product_list')