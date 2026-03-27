# Note form yahan hai - ModelForm use ho rahi hai
from django import forms
from .models import Note


class NoteForm(forms.ModelForm):
    title = forms.CharField(
        max_length=200,
        widget=forms.TextInput(attrs={
            'class': 'field',
            'placeholder': 'Title',
        })
    )
    content = forms.CharField(
        widget=forms.Textarea(attrs={
            'class': 'field',
            'placeholder': 'Write your note here...',
            'rows': 6,
        })
    )
    # Color picker - user apna rang choose kare
    color = forms.CharField(
        max_length=7,
        widget=forms.TextInput(attrs={
            'type': 'color',
            'class': 'color-pick',
        }),
        initial='#FFFF99',
    )

    class Meta:
        model = Note
        # Owner aur timestamps expose nahi karte user ko
        fields = ['title', 'content', 'color']
