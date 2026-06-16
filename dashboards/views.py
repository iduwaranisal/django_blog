# Import the login_required decorator
from django.contrib.auth.decorators import login_required

from django.shortcuts import render, redirect
# Import built-in Django forms for registration and login
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm

# Import the built-in User model
from django.contrib.auth.models import User
# Import Django auth functions
from django.contrib.auth import login, logout

# Import the models to fetch counts
from blog.models import Category, Blog

from django.shortcuts import render, redirect, get_object_or_404
# Import the form we just created
from .forms import CategoryForm

# Import standard slugify function and random text generators
from django.template.defaultfilters import slugify
import random
import string
# Update your form imports to include BlogPostForm
from .forms import CategoryForm, BlogPostForm
# Import the Blog model
from blog.models import Category, Blog

# View for User Registration
def register(request):
    if request.method == 'POST':
        # Pass the POST data to the form
        form = UserCreationForm(request.POST)
        if form.is_valid():
            # Save the new user to the database
            form.save()
            # Redirect to the login page after successful registration
            return redirect('login')
    else:
        # Display an empty form for GET requests
        form = UserCreationForm()

    context = {
        'form': form,
    }
    return render(request, 'register.html', context)

# View for User Login
def login_user(request):
    if request.method == 'POST':
        # Pass the request and POST data to the built-in form
        form = AuthenticationForm(request, request.POST)
        if form.is_valid():
            # Extract the user object and log them in
            user = form.get_user()
            login(request, user)
            # Redirect to the homepage after logging in
            return redirect('home')
    else:
        form = AuthenticationForm()

    context = {
        'form': form,
    }
    return render(request, 'login.html', context)

# View for User Logout
def logout_user(request):
    # Log the user out and redirect to home
    logout(request)
    return redirect('home')

# Dashboard view - only accessible to logged-in users
@login_required(login_url='login')
def dashboard(request):
    # Count the total number of categories and blogs
    category_count = Category.objects.all().count()
    blogs_count = Blog.objects.all().count()

    context = {
        'category_count': category_count,
        'blogs_count': blogs_count,
    }
    return render(request, 'dashboard.html', context)


@login_required(login_url='login')
def categories(request):
    # Fetch all categories from the database
    categories = Category.objects.all()
    context = {
        'categories': categories,
    }
    return render(request, 'dashboard_categories.html', context)

# View to add a new category
@login_required(login_url='login')
def add_category(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            # Save the new category to the database
            form.save()
            # Redirect back to the categories table
            return redirect('categories')
    else:
        form = CategoryForm()

    context = {
        'form': form,
    }
    return render(request, 'dashboard_add_category.html', context)

# View to edit an existing category
@login_required(login_url='login')
def edit_category(request, pk):
    # Fetch the specific category using its primary key (id)
    category = get_object_or_404(Category, pk=pk)

    if request.method == 'POST':
        # Pass the existing instance to the form along with new data
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            return redirect('categories')
    else:
        # Pre-fill the form with the existing category data
        form = CategoryForm(instance=category)

    context = {
        'form': form,
        'category': category,
    }
    return render(request, 'dashboard_edit_category.html', context)

# View to delete a category
@login_required(login_url='login')
def delete_category(request, pk):
    category = get_object_or_404(Category, pk=pk)
    # Delete the category from the database
    category.delete()
    return redirect('categories')


# View to display all blog posts in the dashboard (Step 54)
@login_required(login_url='login')
def posts(request):
    # Fetch all posts from the database
    posts = Blog.objects.all()
    context = {'posts': posts}
    return render(request, 'dashboard_posts.html', context)

# View to add a new blog post (Step 55)
@login_required(login_url='login')
def add_post(request):
    if request.method == 'POST':
        # request.FILES is required when uploading images/files
        form = BlogPostForm(request.POST, request.FILES)
        if form.is_valid():
            # commit=False means "Don't save to the database just yet"
            post = form.save(commit=False)

            # Step 56: Automatically assign the logged-in user as the author
            post.author = request.user

            # Step 57: Generate a unique slug using the title + random characters
            random_string = ''.join(random.choices(string.ascii_lowercase + string.digits, k=4))
            post.slug = slugify(post.title) + '-' + random_string

            # Now save the post to the database
            post.save()
            return redirect('posts')
    else:
        form = BlogPostForm()

    context = {'form': form}
    return render(request, 'dashboard_add_post.html', context)


# View to edit an existing blog post (Step 58)
@login_required(login_url='login')
def edit_post(request, pk):
    # Fetch the post or return 404
    post = get_object_or_404(Blog, pk=pk)
    
    if request.method == 'POST':
        # request.FILES is necessary for updating image uploads
        form = BlogPostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            return redirect('posts')
    else:
        # Pre-populate the form with existing post data
        form = BlogPostForm(instance=post)
        
    context = {
        'form': form,
        'post': post,
    }
    return render(request, 'dashboard_edit_post.html', context)

# View to delete a blog post (Step 59)
@login_required(login_url='login')
def delete_post(request, pk):
    post = get_object_or_404(Blog, pk=pk)
    # Delete the post from the database
    post.delete()
    return redirect('posts')