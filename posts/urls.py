from django.urls import path

from .views import api_posts, api_posts_detail
from rest_framework.authtoken import views

urlpatterns = [
    path('api/v1/posts/', api_posts),
    path('api/v1/posts/<int:pk>/', api_posts_detail),
    path('api/v1/api-token-auth/', views.obtain_auth_token),
]