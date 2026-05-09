from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('entry/new/', views.entry_create, name='entry_create'),
    path('entry/<int:pk>/edit/', views.entry_edit, name='entry_edit'),
    path('entry/<int:pk>/delete/', views.entry_delete, name='entry_delete'),
    path('reminder/new/', views.reminder_create, name='reminder_create'),
    path('reminder/<int:pk>/edit/', views.reminder_edit, name='reminder_edit'),
    path('reminder/<int:pk>/delete/', views.reminder_delete, name='reminder_delete'),
    path('entries/', views.entry_list, name='entry_list'),
]
