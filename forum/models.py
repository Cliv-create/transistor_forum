from django.db import models
from django.contrib.auth.models import AbstractUser

# Custom User
class CustomUser(AbstractUser):
    # 'username' (nickname), 'first_name', 'last_name', 'email' already in AbstractUser
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True, default='avatars/default.png')
    birth_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.username

# Category Model
class Category(models.Model):
    title = models.CharField(max_length=100, unique=True)
    description = models.TextField()
    icon = models.ImageField(upload_to='categories/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name_plural = "Categories"

# Post Model
class Post(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='posts')
    author = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    # Many-to-Many for Likes
    likes = models.ManyToManyField(CustomUser, related_name='post_likes', blank=True)

    def total_likes(self):
        return self.likes.count()

    def __str__(self):
        return f"{self.title} by {self.author.username}"

# Comment Model
class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    author = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    # Many-to-Many for Likes
    likes = models.ManyToManyField(CustomUser, related_name='comment_likes', blank=True)

    def total_likes(self):
        return self.likes.count()

    def __str__(self):
        return f"Comment by {self.author.username} on {self.post.title}"