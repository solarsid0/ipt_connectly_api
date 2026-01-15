from django.shortcuts import render
from django.http import JsonResponse
from .models import User, Post
import json
from django.views.decorators.csrf import csrf_exempt


# GET - Retrieve all users
def get_users(request):
    try:
        # Get all users with specific fields (id, username, email, created_at)
        users = list(User.objects.values('id', 'username', 'email', 'created_at'))
        
        # Return users as JSON, safe=False allows non-dict objects
        return JsonResponse(users, safe=False)
    
    except Exception as e:
        # Return error message with 500 status code if something goes wrong
        return JsonResponse({'error': str(e)}, status=500)


# POST - Create a user
@csrf_exempt  # Disables CSRF protection for this view (only for testing/API) | TRIVIA: CSRF is a secret token check to stop fake requests

def create_user(request):
    if request.method == 'POST':
        try:
            # Parse JSON data from request body
            data = json.loads(request.body)
            
            # Create new user with username and email from data
            user = User.objects.create(username=data['username'], email=data['email'])
            
            # Return success response with user id and 201 status (created)
            return JsonResponse({'id': user.id, 'message': 'User created successfully'}, status=201)
        
        except Exception as e:
            # Return error if user creation fails (e.g., duplicate username/email)
            return JsonResponse({'error': str(e)}, status=400)


# GET - Retrieve all posts
def get_posts(request):
    try:
        # Get all posts with specific fields (id, content, author, created_at)
        posts = list(Post.objects.values('id', 'content', 'author', 'created_at'))
        
        # Return posts as JSON
        return JsonResponse(posts, safe=False)
    
    except Exception as e:
        # Return error message with 500 status code if something goes wrong
        return JsonResponse({'error': str(e)}, status=500)


# POST - Create a post
@csrf_exempt  # Disables CSRF protection for this view (only for testing/API)
def create_post(request):
    if request.method == 'POST':
        try:
            # Parse JSON data from request body
            data = json.loads(request.body)
            
            # Get the author (User) by id from data
            author = User.objects.get(id=data['author'])
            
            # Create new post with content and author
            post = Post.objects.create(content=data['content'], author=author)
            
            # Return success response with post id and 201 status (created)
            return JsonResponse({'id': post.id, 'message': 'Post created successfully'}, status=201)
        
        except User.DoesNotExist:
            # Return error if author doesn't exist in database
            return JsonResponse({'error': 'Author not found'}, status=404)
        
        except Exception as e:
            # Return error for any other issues
            return JsonResponse({'error': str(e)}, status=400)

