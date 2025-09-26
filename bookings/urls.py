from django.urls import path
from .views import BookingList, RegisterUser

urlpatterns = [
    path('bookings/', BookingList.as_view(), name='bookings'),
    path('registration/', RegisterUser.as_view(), name='registration')
]
