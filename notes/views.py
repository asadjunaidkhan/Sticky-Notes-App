# Saare views yahan hain - har view ek page handle karta hai
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib import messages
from django.db.models import Q

from .models import Note
from .forms import NoteForm


def home_redirect(request):
    # Root URL pe agar logged in hai toh notes, warna login
    if request.user.is_authenticated:
        return redirect('note_list')
    return redirect('login')


@login_required  # Sirf logged-in user access kar sakta hai
def note_list(request):
    # Sirf is user ke notes fetch karo
    notes = Note.objects.filter(owner=request.user)

    # Search query agar di gayi hai
    q = request.GET.get('q', '')
    if q:
        notes = notes.filter(Q(title__icontains=q) | Q(content__icontains=q))

    return render(request, 'notes/note_list.html', {'notes': notes, 'q': q})


@login_required
def note_create(request):
    # GET pe khali form, POST pe save karo
    if request.method == 'POST':
        form = NoteForm(request.POST)
        if form.is_valid():
            note = form.save(commit=False)
            note.owner = request.user  # Owner current user set karo
            note.save()
            messages.success(request, 'Note created.')
            return redirect('note_list')
    else:
        form = NoteForm()
    return render(request, 'notes/note_form.html', {'form': form, 'action': 'Create'})


@login_required
def note_edit(request, pk):
    # Sirf is user ka note edit ho sakta hai - doosre ka nahi
    note = get_object_or_404(Note, pk=pk, owner=request.user)
    if request.method == 'POST':
        form = NoteForm(request.POST, instance=note)
        if form.is_valid():
            form.save()
            messages.success(request, 'Note updated.')
            return redirect('note_list')
    else:
        form = NoteForm(instance=note)
    return render(request, 'notes/note_form.html', {'form': form, 'action': 'Edit', 'note': note})


@login_required
def note_delete(request, pk):
    # Confirmation ke baad delete hota hai
    note = get_object_or_404(Note, pk=pk, owner=request.user)
    if request.method == 'POST':
        note.delete()
        messages.success(request, 'Note deleted.')
        return redirect('note_list')
    return render(request, 'notes/note_confirm_delete.html', {'note': note})


def register_view(request):
    # Pehle se logged in hai toh notes pe bhejo
    if request.user.is_authenticated:
        return redirect('note_list')
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # Register ke baad auto login
            return redirect('note_list')
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})
