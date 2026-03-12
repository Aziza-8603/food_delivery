from django.urls import path
from .views import order_list, create_order, order_items_list
urlpatterns = [
    path('', order_list, name='order-list'),
    path('create/', create_order, name='create-order'),
    path('items/',  order_items_list, name='order-items-list'),
]