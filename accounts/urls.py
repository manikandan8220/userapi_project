from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.RegisterView.as_view(), name='register'),
    path('login/', views.JWTLoginView.as_view(), name='login'),  # மாற்றப்பட்டது
    path('profile/', views.ProfileViewV1.as_view(), name='profile'),
]
