from django.urls import path
from .views import MenuDetail
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('menu/', views.menu_page, name='menu-page'),
    path('menu/<int:pk>/', MenuDetail.as_view(), name='menu-item'),
    path('api/menu/<int:pk>/', views.MenuDetail.as_view(), name='menu-detail')
]
