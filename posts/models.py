from django.db import models

# User Model - stores user account info
class User(models.Model):
    username = models.CharField(max_length=100, unique=True)  # must be unique
    email = models.EmailField(unique=True) # must be unique
    created_at = models.DateTimeField(auto_now_add=True)  # timestamp generated when the user was created; auto-records
    
    def __str__(self):
        return self.username


# Post Model - stores user posts/content
class Post(models.Model):
    content = models.TextField()  # text content of the post; no character limit for post content
    author = models.ForeignKey(User, on_delete=models.CASCADE)  # links post to user, deletes post if user deleted
    created_at = models.DateTimeField(auto_now_add=True)  # timestamp when post was made; auto-records
    
    def __str__(self):
        return self.content[:50]  # shows first 50 chars as preview