"""
URL configuration for userapi_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from accounts import views as api_views
from django.http import HttpResponse

def home_view(request):
    return HttpResponse("<h1>Welcome to User API Project</h1>")

urlpatterns = [
    path('', home_view, name='home'),  
    path('admin/', admin.site.urls),
 

    # HTML pages
    path('', include('accounts.urls')),

    # API (versioned in path)
    path('api/<str:version>/auth/register/', api_views.RegisterView.as_view(), name='api_register'),
    path('api/<str:version>/auth/login/', api_views.JWTLoginView.as_view(), name='api_login'),
    path('api/v1/profile/', api_views.ProfileViewV1.as_view(), name='api_profile_v1'),
    path('api/v2/profile/', api_views.ProfileViewV2.as_view(), name='api_profile_v2'),
]