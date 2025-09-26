from django.urls import path
from .views import MenuList, MenuDetail

urlpatterns = [
    path('menu/', MenuList.as_view(), name='menu'),
    path('menu/<int:pk>/', MenuDetail.as_view(), name='menu-item'),
]
