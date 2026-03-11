from django.urls import path
from . import views 

# Define the URL patterns for the blog app
# The empty string '' means that this URL pattern will match the root URL of the blog app
# The name 'post_list' can be used to refer to this URL pattern in templates and other parts of the code

urlpatterns = [
    path('', views.post_list, name='post_list'),
    path('post/<int:pk>/', views.post_detail, name='post_detail'),
    path('post/new/', views.post_new, name='post_new'),
     path('post/<int:pk>/edit/', views.post_edit, name='post_edit'),
]
