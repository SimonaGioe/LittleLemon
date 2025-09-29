from rest_framework import generics
from .models import MenuItem
from .serializers import MenuItemSerializer
from django.shortcuts import render


def home(request):
    return render(request, "home.html")


def menu_page(request):
    items = MenuItem.objects.order_by("name")
    return render(request, "menu.html", {"items": items})


class MenuList(generics.ListCreateAPIView):
    queryset = MenuItem.objects.all()
    serializer_class = MenuItemSerializer


class MenuDetail(generics.RetrieveAPIView):
    queryset = MenuItem.objects.all()
    serializer_class = MenuItemSerializer
