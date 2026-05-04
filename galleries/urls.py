from django.urls import path
from . import views

urlpatterns = [
    path('', views.gallery_list, name='gallery_list'),
    path('create/', views.gallery_create, name='gallery_create'),
    path('<int:pk>/edit/', views.gallery_update, name='gallery_update'),
    path('<int:pk>/delete/', views.gallery_delete, name='gallery_delete'),
    path('<int:pk>/upload/', views.gallery_image_upload, name='gallery_image_upload'),
    path('image/<int:pk>/delete/', views.gallery_image_delete, name='gallery_image_delete'),
    path('<int:pk>/', views.gallery_detail, name='gallery_detail'),
]
