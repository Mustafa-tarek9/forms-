
from django.db import models

# For Way 1 & Way 2
class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()

    def __str__(self):
        return self.name

# For Way 3
class Feedback(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    rating = models.IntegerField(default=5)

    def __str__(self):
        return f"{self.title} (Rating: {self.rating})"
