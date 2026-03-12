from django.urls import path
from .views import cart_list, cart_items, add_to_cart, delete_cart_item
urlpatterns = [
    path('', cart_list, name='cart-list'),
    path('<int:cart_id>/items/', cart_items, name='cart-items'),
    path('add/', add_to_cart, name='add-to-cart'),
    path('delete/<int:pk>/', delete_cart_item, name='delete-cart-item'),
]