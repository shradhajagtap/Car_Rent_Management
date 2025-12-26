from django.urls import path
from . import views

urlpatterns = [

    # 🚗 Car URLs
    path('car_list/', views.car_list, name='car_list'),
    path('', views.add_car, name='add_car'),
    path('update-car/<int:pk>/', views.update_car, name='update_car'),
    path('delete-car/<int:pk>/', views.delete_car, name='delete_car'),

    # 📅 Booking URLs
    path('book-car/<int:car_id>/', views.book_car, name='book_car'),
    path('my-bookings/', views.my_bookings, name='my_bookings'),
    path('cancel-booking/<int:booking_id>/', views.cancel_booking, name='cancel_booking'),

    # 💳 Payment URL
    path('payment/<int:booking_id>/', views.make_payment, name='make_payment'),
]
