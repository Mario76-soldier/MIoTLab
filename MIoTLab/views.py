from django.shortcuts import render, redirect
from django.views.decorators.http import require_http_methods
from django.utils import translation
from django.conf import settings
from django.views.i18n import set_language as django_set_language

from projects.models import Project
from members.models import Member

def index(request):
    """Home page"""
    context = {
        'project_count': Project.objects.count(),
        'member_count': Member.objects.count(),
    }
    return render(request, 'index.html', context)

def research(request):
    """Research page"""
    return render(request, 'research.html')

def set_language(request, language):
    """Set language preference"""
    if language in dict(settings.LANGUAGES):
        # Set language in session
        request.session['django_language'] = language
        # Activate the language immediately
        translation.activate(language)
    
    # Create a response that redirects to referrer or index
    response = redirect(request.META.get('HTTP_REFERER', 'index'))
    
    # Set the language cookie
    response.set_cookie(
        settings.LANGUAGE_COOKIE_NAME,
        language,
        max_age=settings.LANGUAGE_COOKIE_AGE,
        path=settings.LANGUAGE_COOKIE_PATH,
        domain=settings.LANGUAGE_COOKIE_DOMAIN
    )
    
    return response
