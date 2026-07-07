from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from .models import Order, OrderItem
from cart.cart import Cart
from products.models import Product


@login_required
def checkout(request):
    cart = Cart(request)
    if cart.get_count() == 0:
        messages.warning(request, 'Your cart is empty.')
        return redirect('cart-view')

    if request.method == 'POST':
        order = Order.objects.create(
            user=request.user,
            full_name=request.POST.get('full_name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            address=request.POST.get('address'),
            city=request.POST.get('city'),
            state=request.POST.get('state'),
            zip_code=request.POST.get('zip_code'),
            notes=request.POST.get('notes', ''),
            total=cart.get_total_price(),
        )
        for item in cart:
            OrderItem.objects.create(
                order=order,
                product=item['product'],
                product_name=item['product'].name,
                price=item['price'],
                quantity=item['quantity'],
            )
            product = item['product']
            product.stock -= item['quantity']
            product.save()

        cart.clear()
        messages.success(request, f'Order #{order.id} placed successfully!')
        return redirect('order-detail', pk=order.id)

    profile = request.user.profile
    initial = {
        'full_name': f'{request.user.first_name} {request.user.last_name}'.strip(),
        'email': request.user.email,
        'phone': profile.phone,
        'address': profile.address,
    }
    return render(request, 'orders/checkout.html', {
        'cart': cart,
        'initial': initial,
    })


@login_required
def order_list(request):
    if request.user.profile.role == 'admin':
        orders = Order.objects.all()
    else:
        orders = Order.objects.filter(user=request.user)
    return render(request, 'orders/order_list.html', {'orders': orders})


@login_required
def order_detail(request, pk):
    if request.user.profile.role == 'admin':
        order = get_object_or_404(Order, pk=pk)
    else:
        order = get_object_or_404(Order, pk=pk, user=request.user)
    return render(request, 'orders/order_detail.html', {
        'order': order,
        'status_choices': Order.STATUS_CHOICES,
    })


@login_required
@user_passes_test(lambda u: u.profile.role == 'admin')
def order_update_status(request, pk):
    order = get_object_or_404(Order, pk=pk)
    if request.method == 'POST':
        new_status = request.POST.get('status')
        if new_status in dict(Order.STATUS_CHOICES):
            order.status = new_status
            order.save()
            messages.success(request, f'Order #{order.id} status updated to {order.get_status_display()}.')
        else:
            messages.error(request, 'Invalid status.')
    return redirect('order-detail', pk=pk)
