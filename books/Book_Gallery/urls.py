from django.urls import path

from . import views

urlpatterns = [
    path('', views.home,name='home'),
    path('add/', views.addBook, name='addbook'),
    path('login/', views.login,name='login'),
     path('feed/', views.publicfeed,name='publicfeed'),
    path('orders/', views.orders_list,name='orderslist'),
    path('register/', views.register, name='register'),
    path('logout/', views.logout, name='logout'),
    path('profile/', views.user_profile, name='user_profile'),
    path('buy/<int:book_id>/', views.buy_book, name='buy_book'),
    # path('delete/<int:id>/', views.delete_blog, name='delete_blog'),

]