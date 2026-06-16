from django.contrib import admin
from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static
from dashboards import views as DashboardsViews

urlpatterns = [
    path("admin/", admin.site.urls),
    path('', views.home, name='home'),
    path('category/<int:category_id>/', views.posts_by_category, name='posts_by_category'),
    path('post/<slug:slug>/', views.single_post, name='single_post'),
    path('search/', views.search, name='search'),
    
    # Dashboard URL
    path('dashboard/', DashboardsViews.dashboard, name='dashboard'),
    # Dashboard Categories URL
    path('dashboard/categories/', DashboardsViews.categories, name='categories'),
    
    # Auth URLs
    path('register/', DashboardsViews.register, name='register'),
    path('login/', DashboardsViews.login_user, name='login'),
    path('logout/', DashboardsViews.logout_user, name='logout'),
    
    path('dashboard/categories/add/', DashboardsViews.add_category, name='add_category'),
    path('dashboard/categories/edit/<int:pk>/', DashboardsViews.edit_category, name='edit_category'),
    path('dashboard/categories/delete/<int:pk>/', DashboardsViews.delete_category, name='delete_category'),
    
    # Dashboard Blog Posts URLs
    path('dashboard/posts/', DashboardsViews.posts, name='posts'),
    path('dashboard/posts/add/', DashboardsViews.add_post, name='add_post'),
    
    # Dashboard Blog Posts URLs
    path('dashboard/posts/', DashboardsViews.posts, name='posts'),
    path('dashboard/posts/add/', DashboardsViews.add_post, name='add_post'),
    
    # Add these two new lines for Edit and Delete
    path('dashboard/posts/edit/<int:pk>/', DashboardsViews.edit_post, name='edit_post'),
    path('dashboard/posts/delete/<int:pk>/', DashboardsViews.delete_post, name='delete_post'),
    

]



if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
