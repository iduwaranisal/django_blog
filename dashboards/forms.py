from django import forms
# Import the Category model
from blog.models import Blog, Category

# Create a form based on the Category model
class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        # Use all fields from the Category model
        fields = '__all__'
        
        
class BlogPostForm(forms.ModelForm):
    class Meta:
        model = Blog
        # Exclude 'author' and 'slug' as we will set them automatically later
        fields = ('title', 'category', 'blog_image', 'short_description', 'blog_body', 'status', 'is_featured')
        

