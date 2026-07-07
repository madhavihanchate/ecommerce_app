from django.urls import path
from . import views_ui

urlpatterns = [
    path('', views_ui.product_list, name='product-list'),
    path('<slug:slug>/', views_ui.product_detail, name='product-detail'),
]
