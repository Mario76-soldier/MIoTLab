from django.contrib import admin
from .models import Gallery, GalleryImage


@admin.register(Gallery)
class GalleryAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'published_date']
    list_filter = ['published_date']
    search_fields = ['title']


@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    list_display = ['id', 'gallery', 'uploaded_at']
    list_filter = ['gallery', 'uploaded_at']
    search_fields = ['gallery__title']
