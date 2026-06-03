from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Product, Category
from .models import Product
from .forms import ProductForm


@login_required
def product_list(request):
    
    products = Product.objects.all()
    categories = Category.objects.all()  

    
    search_query = request.GET.get('q', '')
    if search_query:
    
        products = products.filter(name__icontains=search_query) | products.filter(sku__icontains=search_query)

    
    category_filter = request.GET.get('category', '')
    if category_filter:
        products = products.filter(category_id=category_filter)

    context = {
        'products': products,
        'categories': categories,
        'search_query': search_query,
        'category_filter': category_filter,
    }
    return render(request, 'inventory/product_list.html', context)

@login_required
def product_create(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Product added successfuly.")
            return redirect('product_list')
        else:
            messages.error(request, "Please correct the errors.")
    else:
        form = ProductForm()
    
    return render(request, 'inventory/product_form.html', {'form': form})

@login_required
def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        product.delete()
        messages.success(request, "Product successfuly deleted.")
        return redirect('product_list')
    
    return render(request, 'inventory/product_confirm_delete.html', {'product': product})