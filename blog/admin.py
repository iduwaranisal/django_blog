from django.contrib import admin
# Import the models we created
from .models import Category, Blog

from .models import Category, Blog, About, SocialLink


# Configuration for the Category model in the admin panel
class CategoryAdmin(admin.ModelAdmin):
    # Automatically fill the slug field based on the category_name
    prepopulated_fields = {'slug': ('category_name',)}
    # Display these columns in the list view
    list_display = ('category_name', 'slug')

# Configuration for the Blog model in the admin panel
class BlogAdmin(admin.ModelAdmin):
    # Automatically fill the slug field based on the title
    prepopulated_fields = {'slug': ('title',)}
    # Display these columns in the list view
    list_display = ('title', 'category', 'author', 'status', 'is_featured')
    # Add a search bar to search by title
    search_fields = ('id', 'title', 'category__category_name', 'status')
    # Add filters on the right sidebar
    list_filter = ('status', 'category')
    # Make these fields editable directly from the list view
    list_editable = ('status', 'is_featured')

# Register the models along with their admin configurations
admin.site.register(Category, CategoryAdmin)
admin.site.register(Blog, BlogAdmin)
admin.site.register(About)
admin.site.register(SocialLink)