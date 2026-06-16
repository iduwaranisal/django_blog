# Import the Category model
from .models import Category, About, SocialLink

# Function to make categories available globally across all templates
def get_categories(request):
    categories = Category.objects.all()
    return dict(categories=categories)

def get_about_and_social(request):
    # Fetch the first 'About' entry
    about = About.objects.first()
    # Fetch all social links
    social_links = SocialLink.objects.all()

    # Return them as a dictionary to be used in templates
    return dict(about=about, social_links=social_links)