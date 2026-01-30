from django.urls import path
from . import views
from .views import create_order
from .views import BookListView, BookDetailView

urlpatterns = [
    path('books/', BookListView.as_view()),       
    path('books/<int:pk>/', BookDetailView.as_view()),  
    path('register/', views.register, name='register'),
    path('login/', views.login, name='login'),
    path('checkout/', create_order),
    path('books/<int:pk>/', views.BookDetailView.as_view(), name='book_detail'),
    path('orders/', views.create_order, name='create_order'),
]






