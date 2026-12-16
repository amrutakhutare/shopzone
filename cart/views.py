from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from products.models import Product
from .models import Cart,CartItem
from django.contrib import messages

# Create your views here.
# add product to cart
@login_required
def add_to_cart(request,product_id):
    if request.method=='POST':
        product=get_object_or_404(Product,id=product_id)
        if product.stock>0:
            cart, created=Cart.objects.get_or_create(
                user=request.user
            )
            cart_item,created=CartItem.objects.get_or_create(
                cart=cart,
                product=product
            )
            if not created:
                cart_item.quantity += 1
            cart_item.save()
        return redirect('cart_view')


# view cart
@login_required
def cart_view(request):
    cart=Cart.objects.filter(user=request.user).first()
    cart_items=cart.items.all() if cart else[]
    total=sum(item.total_price() for item in cart_items)

    return render(request,'cart/cart.html',
                  {
                      'cart_items':cart_items,
                      'total':total
                  })

# update quantity
@login_required
def update_quantity(request, item_id):

    if request.method == 'POST':

        cart_item = get_object_or_404(
            CartItem,
            id=item_id,
            cart__user=request.user
        )

        try:
            quantity = int(request.POST.get('quantity', 1))

            if quantity < 1:
                messages.error(request, "Quantity must be at least 1.")

            elif quantity > cart_item.product.stock:
                messages.error(
                    request,
                    f"Only {cart_item.product.stock} items are available."
                )

            else:
                cart_item.quantity = quantity
                cart_item.save()
                messages.success(request, "Cart quantity updated successfully.")

        except ValueError:
            messages.error(request, "Please enter a valid quantity.")

    return redirect('cart_view')

# Remove product from cart
@login_required
def remove_from_cart(request, item_id):
    if request.method=='POST':
        cart_item=get_object_or_404(CartItem,id=item_id,cart__user=request.user)
        cart_item.delete()
    return redirect('cart_view')