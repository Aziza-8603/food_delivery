from django.shortcuts import render
from rest_framework import generics, permissions, status
from .models import Cart, CartItem
from .serializers import CartItemSerializzer, CartSerializer
from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['GET'])
def cart_list(request):
    carts = Cart.objects.all()
    serializer = CartSerializer(carts, many=True)
    return Response(serializer.data)  

@api_view(['GET'])
def cart_items(request, cart_id):
    try:
        cart = Cart.objects.get(id=cart_id)
    except Cart.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    items = cart.cart_items.all()
    serializer = CartItemSerializzer(items, many=True)
    return Response(serializer.data)
           


@api_view(['POST'])
def add_to_cart(request):
    serializer = CartItemSerializzer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'DELETE'])
def delete_cart_item(request, pk):
    try:
        cart_item = CartItem.objects.get(pk=pk)
    except CartItem.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == "DELETE":
        cart_item.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

    return Response({"message": "Send DELETE request to remove this item"})