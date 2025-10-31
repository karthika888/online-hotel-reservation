from django.urls import path
from.import views
from .views import *
urlpatterns=[path('home/',views.homepage,name='home'),
             path('user_register/',views.user_register,name='user_register'),
             path('',views.user_login,name='user_login'),
             path('user_home/',views.user_home,name='user_home'),
             path('available_rooms/',views.available_rooms,name='available_rooms'),
             path('user_logout/',views.user_logout,name='user_logout'),
             path('book_room/<int:r_id>/',views.book_room,name='book_room'),
             path('admin_add_room/',views.admin_add_room,name='admin_add_room'),
             path('admin_home/',views.admin_home,name='admin_home'),
             path('admin_view_rooms/',views.admin_view_rooms,name='admin_view_rooms'),
             path('admin_view_reservations/',views.admin_view_reservations,name='admin_view_reservations'),
             path('admin_view_category/',views.admin_view_category,name='admin_view_category'),
             path('admin_add_special_rate/',views.admin_add_special_rate,name='admin_add_special_rate')
             ]