from django.db import models
from django.contrib.auth.models import User

# Model for Blog Categories
class Category(models.Model):
    category_name = models.CharField(max_length=50, unique=True)
    # Slug is used for clean URLs (e.g., /category/technology)
    slug = models.SlugField(max_length=100, unique=True)
    description = models.TextField(max_length=255, blank=True)

    # Display the category name in the Django admin panel
    def __str__(self):
        return self.category_name
    
    class Meta:
        verbose_name_plural = 'Categories'
    

# ... (Category model code)

STATUS_CHOICES = (
    ('Draft', 'Draft'),
    ('Published', 'Published')
)

# Model for Blog Posts
class Blog(models.Model):
    title = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=150, unique=True)
    # Link to the Category model
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    # Link to the User model (Author)
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    # Define where uploaded images will be saved
    blog_image = models.ImageField(upload_to='uploads/%Y/%m/%d')
    short_description = models.TextField(max_length=500)
    blog_body = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Draft')
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
    
# ... (Keep existing Category and Blog models) ...

# Model for the "About Us" section
class About(models.Model):
    about_heading = models.CharField(max_length=25)
    about_description = models.TextField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # Fix the plural spelling in the admin panel
    class Meta:
        verbose_name_plural = 'About'

    def __str__(self):
        return self.about_heading

# Model for Social Media Links
class SocialLink(models.Model):
    platform = models.CharField(max_length=25) # e.g., Facebook, Twitter
    url = models.URLField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.platform