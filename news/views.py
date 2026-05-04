from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_http_methods
from django.contrib import messages
from .models import News
from .forms import NewsForm


def root_required(view_func):
    """Decorator to check if user is root (superuser)"""
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('login')
        if not request.user.is_superuser:
            messages.error(request, 'Root 권한이 필요합니다.')
            return redirect('news_list')
        return view_func(request, *args, **kwargs)
    return wrapper


@require_http_methods(["GET"])
def news_list(request):
    """List all news"""
    news_list = News.objects.all().order_by('-published_date')
    return render(request, 'news/news_list.html', {'news_list': news_list})


@require_http_methods(["GET"])
def news_detail(request, pk):
    """View news details"""
    news = get_object_or_404(News, pk=pk)
    return render(request, 'news/news_detail.html', {'news': news})


@root_required
@require_http_methods(["GET", "POST"])
def news_create(request):
    """Create new news (Root only)"""
    if request.method == 'POST':
        form = NewsForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, '뉴스가 생성되었습니다.')
            return redirect('news_list')
    else:
        form = NewsForm()
    
    return render(request, 'news/news_form.html', {'form': form, 'title': '뉴스 생성'})


@root_required
@require_http_methods(["GET", "POST"])
def news_update(request, pk):
    """Update news (Root only)"""
    news = get_object_or_404(News, pk=pk)
    
    if request.method == 'POST':
        form = NewsForm(request.POST, instance=news)
        if form.is_valid():
            form.save()
            messages.success(request, '뉴스가 수정되었습니다.')
            return redirect('news_detail', pk=pk)
    else:
        form = NewsForm(instance=news)
    
    return render(request, 'news/news_form.html', {'form': form, 'news': news, 'title': '뉴스 수정'})


@root_required
@require_http_methods(["POST"])
def news_delete(request, pk):
    """Delete news (Root only)"""
    news = get_object_or_404(News, pk=pk)
    news.delete()
    messages.success(request, '뉴스가 삭제되었습니다.')
    return redirect('news_list')
