from django.urls import path
from . import views

urlpatterns = [ 
    
    path('', views.home_view, name='home'),
    path('product_create/', views.product_create_view, name='product-create'),
    path('products/', views.product_list_view, name='prouct-list'),
    path('product_update/<int:product_id>/', views.product_update_view, name='product-update'),
    path('product_delete/<int:product_id>/', views.product_delete_view, name='product-delete'),
    
    ]