from django.urls import path
from .views import register_user, login_user, get_users

app_name = 'users'

urlpatterns = [
    path('auth/register/', register_user, name='register'),
    path('auth/login/', login_user, name='login'),
    path('all/', get_users, name='get_users'),
]