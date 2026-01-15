from django.urls import path
from . import views

# URL patterns for the posts app
urlpatterns = [
    # GET request to retrieve all users
    path('users/', views.get_users, name='get_users'),
    
    # POST request to create a new user
    path('users/create/', views.create_user, name='create_user'),
    
    # GET request to retrieve all posts
    path('posts/', views.get_posts, name='get_posts'),
    
    # POST request to create a new post
    path('posts/create/', views.create_post, name='create_post'),
]