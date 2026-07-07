from django.urls import path
from . import views

urlpatterns = [
    path('', views.cart_detail, name='api-cart-detail'),
    path('add/', views.cart_add, name='api-cart-add'),
    path('update/', views.cart_update, name='api-cart-update'),
    path('remove/', views.cart_remove, name='api-cart-remove'),
]
