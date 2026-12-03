from django.shortcuts import render, redirect, get_object_or_404
from .models import Product

def delete_product(request, id):
    product = get_object_or_404(Product, id=id)

    if request.method == 'POST':
        product.delete()
        return redirect('index')

    return render(request, 'delete_product.html', {'product': product})