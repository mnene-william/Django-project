
from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
     path('', views.home, name='hello'),
     path('about/', views.about, name='about'),
     path('add_pet/', views.add_pet, name='add_pet'),
     path('pet_list/', views.pet_list, name='pet_list'),
     path('add_books/', views.add_book, name='add_book'),
     path('api/add_books/', views.add_book, name='add_book'),
     path('api/book_list/<int:pk>/', views.book_list, name='book_list'),
     

     path('password_reset', auth_views.PasswordResetView.as_view(template_name='password_reset.html'), name='password_reset'),
     path('password_reset_done', auth_views.PasswordResetDoneView.as_view(template_name='password_reset_done.html'), name='password_reset_done'),
     path('reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(template_name='password_reset_confirm.html'), name='password_reset_confirm'),
     path('reset/done/', auth_views.PasswordResetCompleteView.as_view(template_name='password_reset_complete.html'), name='password_reset_complete'),

]