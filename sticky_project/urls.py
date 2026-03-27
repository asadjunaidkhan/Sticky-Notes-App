# Main URL routing yahan hai
from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from notes import views as note_views

urlpatterns = [
    path('admin/', admin.site.urls),
    # Root pe notes ya login pe bhejo
    path('', note_views.home_redirect, name='home'),
    path('notes/', include('notes.urls')),
    # Django built-in login/logout views
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='/login/'), name='logout'),
    path('register/', note_views.register_view, name='register'),
]
