from django.contrib import admin
from .models import Post # Import the Post model

# Register the Post model with the admin site so we can manage it through the admin interface
admin.site.register(Post) 
