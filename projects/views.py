from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_http_methods
from django.contrib import messages
from .models import Project
from .forms import ProjectForm


def root_required(view_func):
    """Decorator to check if user is root (superuser)"""
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('login')
        if not request.user.is_superuser:
            messages.error(request, 'Root 권한이 필요합니다.')
            return redirect('project_list')
        return view_func(request, *args, **kwargs)
    return wrapper


@require_http_methods(["GET"])
def project_list(request):
    """List all projects"""
    projects = Project.objects.all().order_by('-start_date')
    return render(request, 'projects/project_list.html', {'projects': projects})


@require_http_methods(["GET"])
def project_detail(request, pk):
    """View project details"""
    project = get_object_or_404(Project, pk=pk)
    return render(request, 'projects/project_detail.html', {'project': project})


@root_required
@require_http_methods(["GET", "POST"])
def project_create(request):
    """Create new project (Root only)"""
    if request.method == 'POST':
        form = ProjectForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, '프로젝트가 생성되었습니다.')
            return redirect('project_list')
    else:
        form = ProjectForm()
    
    return render(request, 'projects/project_form.html', {'form': form, 'title': '프로젝트 생성'})


@root_required
@require_http_methods(["GET", "POST"])
def project_update(request, pk):
    """Update project (Root only)"""
    project = get_object_or_404(Project, pk=pk)
    
    if request.method == 'POST':
        form = ProjectForm(request.POST, instance=project)
        if form.is_valid():
            form.save()
            messages.success(request, '프로젝트가 수정되었습니다.')
            return redirect('project_detail', pk=pk)
    else:
        form = ProjectForm(instance=project)
    
    return render(request, 'projects/project_form.html', {'form': form, 'project': project, 'title': '프로젝트 수정'})


@root_required
@require_http_methods(["POST"])
def project_delete(request, pk):
    """Delete project (Root only)"""
    project = get_object_or_404(Project, pk=pk)
    project.delete()
    messages.success(request, '프로젝트가 삭제되었습니다.')
    return redirect('project_list')
