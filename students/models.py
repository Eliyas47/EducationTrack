from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils import timezone
import logging

logger = logging.getLogger(__name__)

class BaseModel(models.Model):
    """Abstract base model with audit trail fields."""
    created_at = models.DateTimeField(auto_now_add=True, help_text="Record creation timestamp")
    updated_at = models.DateTimeField(auto_now=True, help_text="Last update timestamp")
    
    class Meta:
        abstract = True


class Students(BaseModel):
    """Student model with professional tracking and validation."""
    
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('inactive', 'Inactive'),
        ('graduated', 'Graduated'),
        ('suspended', 'Suspended'),
    ]
    
    student_number = models.PositiveIntegerField(
        unique=True,
        help_text="Unique student identification number"
    )
    first_name = models.CharField(
        max_length=60,
        help_text="Student's first name"
    )
    last_name = models.CharField(
        max_length=60,
        help_text="Student's last name"
    )
    email = models.EmailField(
        max_length=100,
        unique=True,
        help_text="Student's email address"
    )
    field_of_study = models.CharField(
        max_length=50,
        help_text="Field of study/major"
    )
    gpa = models.FloatField(
        validators=[MinValueValidator(0.0), MaxValueValidator(4.0)],
        help_text="Grade Point Average (0.0 - 4.0)"
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='active',
        help_text="Student enrollment status"
    )

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['student_number']),
            models.Index(fields=['email']),
            models.Index(fields=['status']),
        ]

    def __str__(self):
        return f'{self.first_name} {self.last_name} (ID: {self.student_number})'
    
    def save(self, *args, **kwargs):
        """Log when student records are created or modified."""
        if self.pk:
            logger.info(f"Updated student: {self.student_number} - {self.full_name}")
        else:
            logger.info(f"Created new student: {self.student_number} - {self.full_name}")
        super().save(*args, **kwargs)
    
    @property
    def full_name(self):
        """Return the student's full name."""
        return f"{self.first_name} {self.last_name}"
    
    
class User(AbstractUser, BaseModel):
    """Custom User model with role-based access control."""
    
    ROLE_CHOICES = [
        ('admin', 'Administrator'),
        ('teacher', 'Teacher'),
        ('student', 'Student'),
    ]
    
    role = models.CharField(
        max_length=10,
        choices=ROLE_CHOICES,
        default='student',
        help_text="User role for permission management"
    )
    is_active = models.BooleanField(
        default=True,
        help_text="Whether the user account is active"
    )
    groups = models.ManyToManyField(
        'auth.Group',
        related_name='edutrack_user_set',
        blank=True,
        help_text="The groups this user belongs to"
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='edutrack_user_set',
        blank=True,
        help_text="Specific permissions for this user"
    )

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['username']),
            models.Index(fields=['email']),
            models.Index(fields=['role']),
        ]

    def __str__(self):
        return f'{self.username} ({self.get_role_display()})'
    
    def save(self, *args, **kwargs):
        """Log user creation or modification."""
        if self.pk:
            logger.info(f"Updated user: {self.username} - Role: {self.role}")
        else:
            logger.info(f"Created new user: {self.username} - Role: {self.role}")
        super().save(*args, **kwargs)