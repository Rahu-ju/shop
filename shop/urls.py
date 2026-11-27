from django.urls import path

from . import views



app_name = 'shop'

urlpatterns = [
    path('', views.home, name='home'),
    path('product_list', views.product_list, name='product_list'),
    path('product_list/<slug:category_slug>/', views.product_list, name='product_list_by_category'),
    path('product_detail/<int:id>/<slug:slug>/', views.product_detail, name='product_detail'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('search/', views.search, name='search_result'),
]
