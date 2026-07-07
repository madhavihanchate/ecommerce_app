from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .cart import Cart
from .serializers import CartSerializer


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def cart_detail(request):
    cart = Cart(request)
    serializer = CartSerializer({
        'items': list(cart),
        'total_price': cart.get_total_price(),
        'item_count': cart.get_count(),
    })
    return Response(serializer.data)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def cart_add(request):
    cart = Cart(request)
    product_id = request.data.get('product_id')
    quantity = int(request.data.get('quantity', 1))
    if not product_id:
        return Response({'error': 'Product ID is required.'}, status=400)
    try:
        cart.add(product_id, quantity)
        return Response({
            'success': True,
            'cart_count': cart.get_count(),
            'total_price': cart.get_total_price(),
        })
    except Exception as e:
        return Response({'error': str(e)}, status=400)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def cart_update(request):
    cart = Cart(request)
    product_id = request.data.get('product_id')
    quantity = int(request.data.get('quantity', 0))
    if not product_id:
        return Response({'error': 'Product ID is required.'}, status=400)
    cart.update(product_id, quantity)
    return Response({
        'success': True,
        'cart_count': cart.get_count(),
        'total_price': cart.get_total_price(),
    })


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def cart_remove(request):
    cart = Cart(request)
    product_id = request.data.get('product_id')
    if not product_id:
        return Response({'error': 'Product ID is required.'}, status=400)
    cart.remove(product_id)
    return Response({
        'success': True,
        'cart_count': cart.get_count(),
        'total_price': cart.get_total_price(),
    })
