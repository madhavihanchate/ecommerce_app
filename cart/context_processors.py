from .cart import Cart


def cart(request):
    if request.user.is_authenticated:
        cart = Cart(request)
        return {
            'cart_count': cart.get_count(),
            'cart_total': cart.get_total_price(),
        }
    return {'cart_count': 0, 'cart_total': 0}
