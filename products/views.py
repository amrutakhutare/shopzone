from django.shortcuts import render,get_object_or_404
from .models import Product,Category

# Create your views here.
# Product List
def product_list(request):
    products=Product.objects.all()
    return render(request, 'products/product_list.html',
                  {'products':products})

# Product details
def product_detail(request, product_id):
    product=get_object_or_404(Product,id=product_id)

    return render(
        request,
        'products/product_detail.html',
        {'product':product}
    )

# search product

def search_products(request):
    query = request.GET.get('q', '').strip()

    products = Product.objects.filter(name__icontains=query)

    return render(request, 'products/search_results.html', {
        'products': products,
        'query': query
    })

# Filter Products by Category
def filter_by_category(request, category_id):
    category = get_object_or_404(Category, id=category_id)

    products = Product.objects.filter(category=category)

    return render(request, 'products/category_products.html', {
        'products': products,
        'category': category
    })