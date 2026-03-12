from django.urls import path
from .views import restaurant_list, create_restaurant, menu_list, create_menu_item, delete_menu_item,restaurant_menu

urlpatterns = [
    path('all/', restaurant_list, name='restaurant-list'),
    path('create/', create_restaurant, name='create-restaurant'),
    path('menu/', menu_list, name='menu-list'),
    path('create-menu-item/', create_menu_item, name='create-menu-item'),
    path('delete-menu-item/<int:pk>/', delete_menu_item, name='delete-menu-item'),
    path('<int:restaurant_id>/menu/', restaurant_menu, name='restaurant-menu'),
]