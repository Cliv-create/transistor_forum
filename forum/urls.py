from django.urls import path
from . import views

urlpatterns = [
    # Главная
    path('', views.home, name='home'),
    
    # Пользователи
    path('register/', views.register, name='register'),
    path('profile/', views.profile, name='profile'),
    
    # Категории
    path('category/create/', views.create_category, name='create_category'),
    path('category/<int:pk>/', views.category_detail, name='category_detail'),
    path('category/<int:pk>/delete/', views.delete_category, name='delete_category'),
    
    # Посты
    path('category/<int:pk>/new_post/', views.create_post, name='create_post'),
    path('post/<int:pk>/', views.post_detail, name='post_detail'),
    path('post/<int:pk>/delete/', views.delete_post, name='delete_post'),
    
    # Комментарии
    path('comment/<int:pk>/delete/', views.delete_comment, name='delete_comment'),
    
    # Лайки
    path('post/<int:pk>/like/', views.like_post, name='like_post'),
    path('comment/<int:pk>/like/', views.like_comment, name='like_comment'),
]