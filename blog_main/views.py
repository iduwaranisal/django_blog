from django.shortcuts import render
from blog.models import Category, Blog
from django.shortcuts import render, get_object_or_404
from django.db.models import Q

def home(request):
    # Fetch all categories

    # Fetch blog posts where 'is_featured' is True and 'status' is Published
    featured_posts = Blog.objects.filter(is_featured=True, status='Published')

    # Fetch blog posts where 'is_featured' is False and 'status' is Published
    # Order by '-updated_at' to show the most recently updated posts first
    recent_posts = Blog.objects.filter(is_featured=False, status='Published').order_by('-updated_at')

    # Create a dictionary to pass all this data to the template
    context = {
        'featured_posts': featured_posts,
        'recent_posts': recent_posts,
    }
    
    # Pass the context dictionary to the 'home.html' template
    return render(request, 'home.html', context)

def posts_by_category(request, category_id):
    # Fetch the category by its ID. 
    # If the ID doesn't exist, it automatically shows a 404 Error page (Try-Except logic)
    category = get_object_or_404(Category, pk=category_id)
    
    # Filter published blog posts that belong to this specific category
    posts = Blog.objects.filter(status='Published', category=category)
    
    context = {
        'posts': posts,
        'category': category,
    }
    
    # Render a new template with the filtered posts
    return render(request, 'posts_by_category.html', context)


def single_post(request, slug):
    # Fetch the specific blog post using its slug
    # Ensure it only fetches published posts
    post = get_object_or_404(Blog, slug=slug, status='Published')

    context = {
        'single_post': post,
    }

    # Render the single post template
    return render(request, 'single_post.html', context)


# View function for the search functionality
def search(request):
    # Get the search term from the URL (e.g., ?keyword=python)
    keyword = request.GET.get('keyword')

    # Fetch all published blogs first
    blogs = Blog.objects.filter(status='Published')

    # If the user typed a keyword, filter the blogs
    if keyword:
        blogs = blogs.filter(
            # Search in title OR short_description OR blog_body
            # 'icontains' means case-insensitive matching
            Q(title__icontains=keyword) | 
            Q(short_description__icontains=keyword) | 
            Q(blog_body__icontains=keyword)
        )

    context = {
        'blogs': blogs,
        'keyword': keyword,
    }

    return render(request, 'search.html', context)