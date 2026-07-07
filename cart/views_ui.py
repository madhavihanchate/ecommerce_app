from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.contrib import messages
from products.models import Product
from .cart import Cart


@login_required
def cart_view(request):
    cart = Cart(request)
    return render(request, 'cart/cart_view.html', {'cart': cart})


@login_required
def cart_add(request):
    if request.method == 'POST':
        cart = Cart(request)
        product_id = request.POST.get('product_id')
        quantity = int(request.POST.get('quantity', 1))
        product = get_object_or_404(Product, id=product_id, is_active=True)
        if quantity > product.stock:
            return JsonResponse({'success': False, 'error': 'Not enough stock.'})
        cart.add(product_id, quantity)
        return JsonResponse({
            'success': True,
            'cart_count': cart.get_count(),
            'total_price': str(cart.get_total_price()),
        })
    return JsonResponse({'success': False, 'error': 'Invalid request.'})


@login_required
def cart_update(request):
    if request.method == 'POST':
        cart = Cart(request)
        product_id = request.POST.get('product_id')
        quantity = int(request.POST.get('quantity', 0))
        cart.update(product_id, quantity)
        return JsonResponse({
            'success': True,
            'cart_count': cart.get_count(),
            'total_price': str(cart.get_total_price()),
        })
    return JsonResponse({'success': False, 'error': 'Invalid request.'})


@login_required
def cart_remove(request):
    if request.method == 'POST':
        cart = Cart(request)
        product_id = request.POST.get('product_id')
        cart.remove(product_id)
        return JsonResponse({
            'success': True,
            'cart_count': cart.get_count(),
            'total_price': str(cart.get_total_price()),
        })
    return JsonResponse({'success': False, 'error': 'Invalid request.'})
