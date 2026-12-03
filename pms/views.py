from django.shortcuts import render, redirect, get_object_or_404
from .models import Product

def update_product(request, id):
    product = get_object_or_404(Product, id=id)

    if request.method == "POST":
        product.product_name = request.POST.get("prod_name")
        product.category = request.POST.get("category")
        product.price = request.POST.get("price")
        product.quantity = request.POST.get("quantity")

        product.save() # saves to the db.

        return redirect('index')
    else:
        product = None # if it's not a POST req.

    return render(request, "update_product.html", {"product": product})
        
def display_products(request):
    products = Product.objects.all() # lists all products.
    return render(request, "display_products.html", {"products": products})

def index(request):
    products = Product.objects.all()
    return render(request, 'index.html', {'products': products})

def delete_product(request, id):
    product = get_object_or_404(Product, id=id)

    if request.method == 'POST':
        product.delete()
        return redirect('index')

    return render(request, 'delete_product.html', {'product': product})