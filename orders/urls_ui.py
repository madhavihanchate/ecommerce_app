from django.urls import path
from . import views_ui

urlpatterns = [
    path('checkout/', views_ui.checkout, name='checkout'),
    path('', views_ui.order_list, name='order-list'),
    path('<int:pk>/', views_ui.order_detail, name='order-detail'),
    path('<int:pk>/status/', views_ui.order_update_status, name='order-update-status'),
]
