from django.shortcuts import redirect, render
from .models import Product
from .forms import ProductForm

# Create your views here.
def home_view(request):                      
    return render(request, 'invApp/home.html')

# create a view to create a new product
def product_create_view(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('prouct-list')
    else:
        form = ProductForm()
    return render(request, 'invApp/product_form.html', {'form': form}) 

# create a view to  list products

def product_list_view(request):
    products = Product.objects.all()
    return render(request, 'invApp/product_list.html', {'products': products})





# create a view to update a product
def product_update_view(request, product_id):
    product = Product.objects.get(product_id=product_id)
    if request.method == 'POST':
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            return redirect('prouct-list')
    else:
        form = ProductForm(instance=product)
    return render(request, 'invApp/product_form.html', {'form': form})


def product_delete_view(request, product_id):
    product = Product.objects.get(product_id = product_id)
    if request.method == 'POST':
        product.delete()
        return redirect('prouct-list')
    return render(request, 'invApp/product_confirm.html', {'product': product})