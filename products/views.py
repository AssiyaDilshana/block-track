from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import ProductForm
from .models import Product


# Add Product View
@login_required
def add_product(request):

    # Allow only Manufacturer
    if request.user.role != "manufacturer":
        return redirect('dashboard')

    if request.method == "POST":
        form = ProductForm(request.POST)
        if form.is_valid():
            product = form.save(commit=False)
            product.manufacturer = request.user
            product.save()
            return redirect('dashboard')
    else:
        form = ProductForm()

    return render(request, 'add_product.html', {'form': form})


# Track Product View
def track_product(request):
    product = None
    error = None

    if request.method == "POST":
        product_id = request.POST.get("product_id")

        try:
            product = Product.objects.get(product_id=product_id)
        except Product.DoesNotExist:
            error = "Product not found."

    return render(request, "track_product.html", {
        "product": product,
        "error": error
    })
