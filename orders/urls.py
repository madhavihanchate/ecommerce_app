from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'', views.OrderViewSet, basename='order')

urlpatterns = [
    path('checkout/', views.checkout, name='api-checkout'),
    path('my-orders/', views.my_orders, name='api-my-orders'),
    path('', include(router.urls)),
]
