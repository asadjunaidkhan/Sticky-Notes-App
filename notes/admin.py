# Admin panel mein Note model register kar rahe hain
from django.contrib import admin
from .models import Note

@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    list_display = ['title', 'owner', 'color', 'created_at']
    list_filter = ['owner']
    search_fields = ['title', 'content']
