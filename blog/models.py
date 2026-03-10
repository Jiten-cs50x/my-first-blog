from django.db import models # Import the models module from Django
from django.conf import settings # Import settings to access the user model
from django.utils import timezone # Import timezone to handle date and time fields

# models.py is where we define the data structure of our application. Each model corresponds to a database table, 
# and each attribute of the model corresponds to a field in that table. 
# In this case, we are defining a Post model for our blog application.
#n Django, models.Model is the base class that tells Django:
#“This Python class should be treated as a database table.”

class Post(models.Model): 


#ForeignKey creates a relationship between tables.So the Post table links to the User table.

# on_delete=models.CASCADE

# This tells Django:

# If the user is deleted, delete all their posts too

    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    text = models.TextField()
    created_date = models.DateTimeField(default=timezone.now)
    published_date = models.DateTimeField(blank=True, null=True)

    def publish(self):
        self.published_date = timezone.now()
        self.save()

    def __str__(self):
        return self.title

# Create your models here.
