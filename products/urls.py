from django.urls import path
from .import views

urlpatterns=[
    path('',views.product_list, name='product_list'),
    path('<int:product_id>/',views.product_detail, name='product_detail'),
    path('search/', views.search_products, name='search_products'),
    path('category/<int:category_id>/', views.filter_by_category, name='filter_by_category'),
]