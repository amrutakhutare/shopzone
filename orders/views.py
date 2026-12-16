
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction
from cart.models import Cart, CartItem
from .models import Order, OrderItem


@login_required
def checkout(request):

    cart = Cart.objects.filter(user=request.user).first()

    if not cart or not cart.items.exists():
        messages.error(request, "Your cart is empty.")
        return redirect('cart_view')

    cart_items = cart.items.all()

    if request.method == 'POST':

        full_name = request.POST.get('full_name', '').strip()
        phone = request.POST.get('phone', '').strip()
        address = request.POST.get('address', '').strip()
        city = request.POST.get('city', '').strip()
        postal_code = request.POST.get('postal_code', '').strip()

        if not all([full_name, phone, address, city, postal_code]):
            messages.error(request, "Please fill in all delivery details.")
            return render(request, 'orders/checkout.html',
                          {'cart_items': cart_items})

        with transaction.atomic():

            # Check stock before creating the order
            for item in cart_items:
                if item.quantity > item.product.stock:
                    messages.error(
                        request,
                        f"Not enough stock for {item.product.name}."
                    )
                    return redirect('cart_view')

            total = sum(
                item.product.price * item.quantity
                for item in cart_items
            )

            order = Order.objects.create(
                user=request.user,
                full_name=full_name,
                phone=phone,
                address=address,
                city=city,
                postal_code=postal_code,
                total_amount=total
            )

            for item in cart_items:

                OrderItem.objects.create(
                    order=order,
                    product_name=item.product.name,
                    price=item.product.price,
                    quantity=item.quantity
                )

                item.product.stock -= item.quantity
                item.product.save()

            cart_items.delete()

        return redirect('order_success', order_id=order.id)

    return render(
        request,
        'orders/checkout.html',
        {'cart_items': cart_items}
    )


@login_required
def order_success(request, order_id):

    order = get_object_or_404(
        Order,
        id=order_id,
        user=request.user
    )

    return render(
        request,
        'orders/order_success.html',
        {'order': order}
    )

# my orders page
@login_required
def my_orders(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')

    return render(request, 'orders/my_orders.html', {
        'orders': orders
    })


