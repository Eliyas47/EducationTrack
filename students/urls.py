from django.urls import path
from . import views
from .views import (
    RegisterView, LoginView, AdminOnlyView, ProtectedEndpoint,
    CustomPasswordResetView, StudentsAPIView, logout_view
)
from django.contrib.auth import views as auth_views

urlpatterns = [
    # CRUD Views
    path('', views.index, name="index"),
    path('<int:id>/', views.view_student, name='view_student'),
    path('add/', views.add, name='add'),
    path('edit/<int:id>/', views.edit, name='edit'),
    path('delete/<int:id>/', views.delete, name='delete'),
    
    # Authentication Views
    path('login-page/', views.login_view, name='login-page'),
    path('logout/', logout_view, name='logout'),
    path('health/', views.health_check, name='health_check'),
    
    # API Endpoints
    path('api/register/', RegisterView.as_view(), name='api-register'),
    path('api/login/', LoginView.as_view(), name='api-login'),
    path('api/students/', StudentsAPIView.as_view(), name='api-students'),
    path('api/admin-only/', AdminOnlyView.as_view(), name='api-admin-only'),
    path('api/protected/', ProtectedEndpoint.as_view(), name='api-protected'),
    
    # Password Reset
    path('password-reset/', CustomPasswordResetView.as_view(template_name='students/password_reset.html'), name='password_reset'),
    path('password-reset/done/', auth_views.PasswordResetDoneView.as_view(template_name='students/password_reset_done.html'), name='password_reset_done'),
    path('reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(template_name='students/password_reset_confirm.html'), name='password_reset_confirm'),
    path('reset/done/', auth_views.PasswordResetCompleteView.as_view(template_name='students/password_reset_complete.html'), name='password_reset_complete'),
]
