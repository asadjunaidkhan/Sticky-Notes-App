# Note model yahan define hai - database table banta hai isse
from django.db import models
from django.contrib.auth.models import User


class Note(models.Model):
    # Note ka title
    title = models.CharField(max_length=200)
    # Note ka main text
    content = models.TextField()
    # Background color for the note card
    color = models.CharField(max_length=7, default='#FFFF99')
    # Yeh automatically set hota hai jab note banta hai
    created_at = models.DateTimeField(auto_now_add=True)
    # Yeh automatically update hota hai jab note edit hota hai
    updated_at = models.DateTimeField(auto_now=True)
    # Kaunse user ka note hai
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notes')

    class Meta:
        # Nayi notes pehle dikhao
        ordering = ['-created_at']

    def __str__(self):
        return self.title
