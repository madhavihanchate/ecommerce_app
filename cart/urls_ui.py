from django.urls import path
from . import views_ui

urlpatterns = [
    path('', views_ui.cart_view, name='cart-view'),
    path('add/', views_ui.cart_add, name='cart-add'),
    path('update/', views_ui.cart_update, name='cart-update'),
    path('remove/', views_ui.cart_remove, name='cart-remove'),
]
