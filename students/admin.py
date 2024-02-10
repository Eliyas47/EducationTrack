from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import Students, User


@admin.register(Students)
class StudentsAdmin(admin.ModelAdmin):
    """Professional admin interface for Student model."""
    
    list_display = ('student_number', 'full_name', 'email', 'field_of_study', 'gpa', 'status', 'created_at')
    list_filter = ('status', 'field_of_study', 'created_at', 'updated_at')
    search_fields = ('student_number', 'first_name', 'last_name', 'email', 'field_of_study')
    
    fieldsets = (
        ('Student Information', {
            'fields': ('student_number', 'first_name', 'last_name', 'email')
        }),
        ('Academic Information', {
            'fields': ('field_of_study', 'gpa', 'status')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',),
            'description': 'Record creation and modification times'
        }),
    )
    
    readonly_fields = ('created_at', 'updated_at', 'full_name')
    ordering = ('-created_at',)
    
    def full_name(self, obj):
        """Display student's full name."""
        return obj.full_name
    full_name.short_description = 'Full Name'
    
    def get_readonly_fields(self, request, obj=None):
        """Make student_number read-only after creation."""
        if obj:  # Editing an existing object
            return self.readonly_fields + ('student_number',)
        return self.readonly_fields


@admin.register(User)
class CustomUserAdmin(BaseUserAdmin):
    """Professional admin interface for User model."""
    
    list_display = ('username', 'email', 'role', 'is_staff', 'is_active', 'created_at')
    list_filter = ('role', 'is_staff', 'is_active', 'created_at')
    search_fields = ('username', 'email', 'first_name', 'last_name')
    
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Personal info', {'fields': ('first_name', 'last_name', 'email')}),
        ('Role & Permissions', {'fields': ('role', 'is_staff', 'is_active', 'groups', 'user_permissions')}),
        ('Important dates', {
            'fields': ('last_login', 'date_joined', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    readonly_fields = ('created_at', 'updated_at', 'last_login', 'date_joined')
    ordering = ('-created_at',)
    
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'email', 'password1', 'password2', 'role'),
        }),
    )

    def save_model(self, request, obj, form, change):
        """Log when users are created or modified."""
        super().save_model(request, obj, form, change)
        import logging
        logger = logging.getLogger(__name__)
        if change:
            logger.info(f"Admin {request.user} updated user {obj.username}")
        else:
            logger.info(f"Admin {request.user} created user {obj.username}")


# Customize admin site
admin.site.site_header = "EduTrack Administration"
admin.site.site_title = "EduTrack Admin"
admin.site.index_title = "Welcome to EduTrack Administration"

