from django.urls import path
from . import views

urlpatterns = [
    path('', views.member_list, name='member_list'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('create/', views.member_create, name='member_create'),
    path('<str:email>/edit/', views.member_update, name='member_update'),
    path('<str:email>/delete/', views.member_delete, name='member_delete'),
    path('<str:email>/', views.member_detail, name='member_detail'),
]
