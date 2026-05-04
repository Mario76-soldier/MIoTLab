from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.views.decorators.http import require_http_methods
from django.contrib import messages
from .models import Member
from .forms import MemberForm


def root_required(view_func):
    """Decorator to check if user is root (superuser)"""
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('login')
        if not request.user.is_superuser:
            messages.error(request, 'Root 권한이 필요합니다.')
            return redirect('member_list')
        return view_func(request, *args, **kwargs)
    return wrapper


@require_http_methods(["GET", "POST"])
def login_view(request):
    """User login"""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            return redirect('member_list')
        else:
            messages.error(request, '사용자명 또는 비밀번호가 잘못되었습니다.')
    
    return render(request, 'auth/login.html')


@login_required(login_url='login')
@require_http_methods(["GET"])
def logout_view(request):
    """User logout"""
    logout(request)
    messages.success(request, '로그아웃되었습니다.')
    return redirect('member_list')


@require_http_methods(["GET"])
def member_list(request):
    """List all members"""
    members = Member.objects.all()
    return render(request, 'members/member_list.html', {'members': members})


@require_http_methods(["GET"])
def member_detail(request, email):
    """View member details"""
    member = get_object_or_404(Member, email=email)
    return render(request, 'members/member_detail.html', {'member': member})


@root_required
@require_http_methods(["GET", "POST"])
def member_create(request):
    """Create new member (Root only)"""
    if request.method == 'POST':
        form = MemberForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, '멤버가 생성되었습니다.')
            return redirect('member_list')
    else:
        form = MemberForm()
    
    return render(request, 'members/member_form.html', {'form': form, 'title': '멤버 생성'})


@root_required
@require_http_methods(["GET", "POST"])
def member_update(request, email):
    """Update member (Root only)"""
    member = get_object_or_404(Member, email=email)
    
    if request.method == 'POST':
        form = MemberForm(request.POST, request.FILES, instance=member)
        if form.is_valid():
            form.save()
            messages.success(request, '멤버가 수정되었습니다.')
            return redirect('member_detail', email=email)
    else:
        form = MemberForm(instance=member)
    
    return render(request, 'members/member_form.html', {'form': form, 'member': member, 'title': '멤버 수정'})


@root_required
@require_http_methods(["POST"])
def member_delete(request, email):
    """Delete member (Root only)"""
    member = get_object_or_404(Member, email=email)
    member.delete()
    messages.success(request, '멤버가 삭제되었습니다.')
    return redirect('member_list')
