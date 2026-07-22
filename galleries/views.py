from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_http_methods
from django.contrib import messages
from .models import Gallery, GalleryImage
from .forms import GalleryForm, GalleryImageForm


def root_required(view_func):
    """Decorator to check if user is root (superuser)"""
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('login')
        if not request.user.is_superuser:
            messages.error(request, 'Root 권한이 필요합니다.')
            return redirect('gallery_list')
        return view_func(request, *args, **kwargs)
    return wrapper


@require_http_methods(["GET"])
def gallery_list(request):
    """List all galleries"""
    galleries = Gallery.objects.prefetch_related('images').all()
    return render(request, 'galleries/gallery_list.html', {'galleries': galleries})


@require_http_methods(["GET"])
def gallery_detail(request, pk):
    """View gallery details with images"""
    gallery = get_object_or_404(Gallery, pk=pk)
    images = gallery.images.all().order_by('uploaded_at', 'pk')
    return render(request, 'galleries/gallery_detail.html', {'gallery': gallery, 'images': images})


@root_required
@require_http_methods(["GET", "POST"])
def gallery_create(request):
    """Create new gallery (Root only)"""
    if request.method == 'POST':
        form = GalleryForm(request.POST, request.FILES)
        if form.is_valid():
            gallery = form.save()
            for image_file in form.cleaned_data['images']:
                GalleryImage.objects.create(gallery=gallery, image=image_file)
            messages.success(request, '갤러리가 생성되었습니다.')
            return redirect('gallery_list')
    else:
        form = GalleryForm()

    return render(request, 'galleries/gallery_form.html', {'form': form, 'title': '갤러리 생성'})


@root_required
@require_http_methods(["GET", "POST"])
def gallery_update(request, pk):
    """Update gallery (Root only)"""
    gallery = get_object_or_404(Gallery, pk=pk)

    if request.method == 'POST':
        form = GalleryForm(request.POST, request.FILES, instance=gallery)
        if form.is_valid():
            gallery = form.save()
            for image_file in form.cleaned_data['images']:
                GalleryImage.objects.create(gallery=gallery, image=image_file)
            messages.success(request, '갤러리가 수정되었습니다.')
            return redirect('gallery_detail', pk=pk)
    else:
        form = GalleryForm(instance=gallery)

    return render(request, 'galleries/gallery_form.html', {'form': form, 'gallery': gallery, 'title': '갤러리 수정'})


@root_required
@require_http_methods(["POST"])
def gallery_delete(request, pk):
    """Delete gallery (Root only)"""
    gallery = get_object_or_404(Gallery, pk=pk)
    gallery.delete()
    messages.success(request, '갤러리가 삭제되었습니다.')
    return redirect('gallery_list')


@root_required
@require_http_methods(["GET", "POST"])
def gallery_image_upload(request, pk):
    """Upload image to gallery (Root only)"""
    gallery = get_object_or_404(Gallery, pk=pk)
    
    if request.method == 'POST':
        form = GalleryImageForm(request.POST, request.FILES)
        if form.is_valid():
            image = form.save(commit=False)
            image.gallery = gallery
            image.save()
            messages.success(request, '이미지가 업로드되었습니다.')
            return redirect('gallery_detail', pk=pk)
    else:
        form = GalleryImageForm()
    
    return render(request, 'galleries/image_upload.html', {'form': form, 'gallery': gallery})


@root_required
@require_http_methods(["POST"])
def gallery_image_delete(request, pk):
    """Delete image from gallery (Root only)"""
    image = get_object_or_404(GalleryImage, pk=pk)
    gallery_pk = image.gallery.pk
    image.delete()
    messages.success(request, '이미지가 삭제되었습니다.')
    return redirect('gallery_detail', pk=gallery_pk)
