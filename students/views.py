from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponseRedirect, JsonResponse
from django.urls import reverse
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.db.models import Q
from django.views.decorators.http import require_http_methods
from django.contrib.auth.decorators import permission_required
from .models import Students
from .forms import StudentForm, CustomUserCreationForm
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from rest_framework_simplejwt.tokens import RefreshToken
from .permissions import IsAdmin
from rest_framework_simplejwt.views import TokenObtainPairView
from django.contrib.auth import logout
from django.contrib.auth.views import PasswordResetView
from django.core.mail import send_mail
from django.conf import settings
from django.utils import timezone
import logging

logger = logging.getLogger(__name__)

# Constants
ITEMS_PER_PAGE = 10


@login_required
def index(request):
    """Display all students with search and pagination."""
    try:
        query = request.GET.get('q', '')
        status_filter = request.GET.get('status', '')
        
        students_list = Students.objects.all()
        
        # Apply search filter
        if query:
            students_list = students_list.filter(
                Q(student_number__icontains=query) |
                Q(first_name__icontains=query) |
                Q(last_name__icontains=query) |
                Q(email__icontains=query) |
                Q(field_of_study__icontains=query)
            )
            logger.info(f"User {request.user} searched for: {query}")
        
        # Apply status filter
        if status_filter:
            students_list = students_list.filter(status=status_filter)
        
        # Pagination
        paginator = Paginator(students_list, ITEMS_PER_PAGE)
        page = request.GET.get('page')
        
        try:
            students = paginator.page(page)
        except PageNotAnInteger:
            students = paginator.page(1)
        except EmptyPage:
            students = paginator.page(paginator.num_pages)
        
        context = {
            'students': students,
            'query': query,
            'status_filter': status_filter,
            'status_choices': Students.STATUS_CHOICES,
        }
        return render(request, 'students/index.html', context)
    except Exception as e:
        logger.error(f"Error in index view: {str(e)}")
        messages.error(request, 'An error occurred while loading student list')
        return render(request, 'students/index.html', {'students': [], 'error': True})


@login_required
def view_student(request, id):
    """View detailed student information."""
    try:
        student = get_object_or_404(Students, pk=id)
        logger.info(f"User {request.user} viewed student: {student.student_number}")
        return render(request, 'students/view.html', {'student': student})
    except Exception as e:
        logger.error(f"Error viewing student {id}: {str(e)}")
        messages.error(request, 'Student not found')
        return redirect('index')


@login_required
@require_http_methods(["GET", "POST"])
def add(request):
    """Create a new student record."""
    try:
        if request.method == 'POST':
            form = StudentForm(request.POST)
            if form.is_valid():
                student = form.save()
                logger.info(f"User {request.user} created student: {student.student_number}")
                messages.success(request, f'Student {student.full_name} added successfully!')
                return redirect('index')
            else:
                for field, errors in form.errors.items():
                    for error in errors:
                        messages.error(request, f'{field}: {error}')
        else:
            form = StudentForm()
        
        return render(request, 'students/add.html', {'form': form})
    
    except Exception as e:
        logger.error(f"Error adding student: {str(e)}")
        messages.error(request, 'An error occurred while adding the student')
        return render(request, 'students/add.html', {'form': StudentForm()})


@login_required
@require_http_methods(["GET", "POST"])
def edit(request, id):
    """Edit an existing student record."""
    try:
        student = get_object_or_404(Students, pk=id)
        
        if request.method == 'POST':
            form = StudentForm(request.POST, instance=student)
            if form.is_valid():
                form.save()
                logger.info(f"User {request.user} updated student: {student.student_number}")
                messages.success(request, f'Student {student.full_name} updated successfully!')
                return redirect('index')
            else:
                for field, errors in form.errors.items():
                    for error in errors:
                        messages.error(request, f'{field}: {error}')
        else:
            form = StudentForm(instance=student)
        
        return render(request, 'students/edit.html', {'form': form, 'student': student})
    
    except Students.DoesNotExist:
        logger.warning(f"User {request.user} tried to edit non-existent student: {id}")
        messages.error(request, 'Student not found')
        return redirect('index')
    except Exception as e:
        logger.error(f"Error editing student {id}: {str(e)}")
        messages.error(request, 'An error occurred while editing the student')
        return redirect('index')


@login_required
@require_http_methods(["POST"])
def delete(request, id):
    """Delete a student record."""
    try:
        student = get_object_or_404(Students, pk=id)
        student_name = student.full_name
        student.delete()
        logger.info(f"User {request.user} deleted student: {student.student_number}")
        messages.success(request, f'Student {student_name} deleted successfully!')
    except Students.DoesNotExist:
        logger.warning(f"User {request.user} tried to delete non-existent student: {id}")
        messages.error(request, 'Student not found')
    except Exception as e:
        logger.error(f"Error deleting student {id}: {str(e)}")
        messages.error(request, 'An error occurred while deleting the student')
    
    return HttpResponseRedirect(reverse('index'))


class RegisterView(APIView):
    """API endpoint for user registration."""
    
    def post(self, request):
        try:
            username = request.data.get('username')
            password = request.data.get('password')
            email = request.data.get('email')
            role = request.data.get('role', 'student')

            if not username or not password:
                return Response(
                    {"error": "Username and password are required"},
                    status=status.HTTP_400_BAD_REQUEST
                )

            if User.objects.filter(username=username).exists():
                logger.warning(f"Registration attempt with existing username: {username}")
                return Response(
                    {"error": "Username already exists"},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            if email and User.objects.filter(email=email).exists():
                logger.warning(f"Registration attempt with existing email: {email}")
                return Response(
                    {"error": "Email already registered"},
                    status=status.HTTP_400_BAD_REQUEST
                )

            user = User.objects.create_user(username=username, password=password, email=email or '', role=role)
            logger.info(f"New user registered: {username} with role: {role}")
            return Response(
                {"message": "User registered successfully", "user_id": user.id},
                status=status.HTTP_201_CREATED
            )
        except Exception as e:
            logger.error(f"Registration error: {str(e)}")
            return Response(
                {"error": "Registration failed"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class LoginView(APIView):
    """API endpoint for user login."""
    
    def post(self, request):
        try:
            username = request.data.get('username')
            password = request.data.get('password')

            if not username or not password:
                return Response(
                    {"error": "Username and password are required"},
                    status=status.HTTP_400_BAD_REQUEST
                )

            user = authenticate(username=username, password=password)

            if user is not None:
                refresh = RefreshToken.for_user(user)
                logger.info(f"User {username} logged in successfully")
                return Response({
                    'refresh': str(refresh),
                    'access': str(refresh.access_token),
                    'user': {
                        'id': user.id,
                        'username': user.username,
                        'role': user.role if hasattr(user, 'role') else 'student'
                    }
                }, status=status.HTTP_200_OK)
            
            logger.warning(f"Failed login attempt for username: {username}")
            return Response(
                {"error": "Invalid username or password"},
                status=status.HTTP_401_UNAUTHORIZED
            )
        except Exception as e:
            logger.error(f"Login error: {str(e)}")
            return Response(
                {"error": "Login failed"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class AdminOnlyView(APIView):
    """API endpoint restricted to admin users only."""
    permission_classes = [IsAdmin]

    def get(self, request):
        try:
            logger.info(f"Admin {request.user} accessed admin-only view")
            return Response({
                "message": "This is an admin-only view",
                "user": request.user.username
            })
        except Exception as e:
            logger.error(f"Admin view error: {str(e)}")
            return Response(
                {"error": "Request failed"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


def login_view(request):
    """Web form login view."""
    try:
        if request.method == 'POST':
            username = request.POST.get('username', '').strip()
            password = request.POST.get('password', '')
            
            if not username or not password:
                messages.error(request, 'Please enter both username and password.')
                return render(request, 'students/login.html')
            
            user = authenticate(request, username=username, password=password)
            if user is not None:
                if user.is_active:
                    login(request, user)
                    logger.info(f"User {username} logged in via web form")
                    messages.success(request, f'Welcome back, {user.username}!')
                    return redirect('/students/')
                else:
                    logger.warning(f"Login attempt by inactive user: {username}")
                    messages.error(request, 'Your account is disabled.')
            else:
                logger.warning(f"Failed login attempt for username: {username}")
                messages.error(request, 'Invalid username or password.')
        
        return render(request, 'students/login.html')
    except Exception as e:
        logger.error(f"Login view error: {str(e)}")
        messages.error(request, 'An error occurred during login.')
        return render(request, 'students/login.html')


def logout_view(request):
    """Web form logout view."""
    try:
        username = request.user.username
        logout(request)
        logger.info(f"User {username} logged out")
        messages.success(request, 'You have been logged out successfully.')
    except Exception as e:
        logger.error(f"Logout error: {str(e)}")
    
    return redirect('/login-page/')


def health_check(request):
    """Lightweight health endpoint for Docker and load balancers."""
    return JsonResponse({
        'status': 'ok',
        'service': 'EduTrack',
        'timestamp': timezone.now().isoformat(),
    })


class LoginAPIView(TokenObtainPairView):
    """API Token obtainment view (provided by DRF-SimpleJWT)."""
    pass


class ProtectedEndpoint(APIView):
    """Protected API endpoint that requires authentication."""
    permission_classes = [IsAuthenticated]

    def get(self, request):
        try:
            logger.info(f"User {request.user} accessed protected endpoint")
            return Response({
                "message": "You have successfully accessed a protected endpoint!",
                "user": request.user.username,
                "timestamp": str(timezone.now())
            })
        except Exception as e:
            logger.error(f"Protected endpoint error: {str(e)}")
            return Response(
                {"error": "Request failed"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class StudentsAPIView(APIView):
    """API endpoint for managing students."""
    permission_classes = [IsAuthenticated]

    def get(self, request):
        """Retrieve all students with pagination."""
        try:
            page = request.query_params.get('page', 1)
            paginator = Paginator(Students.objects.all(), ITEMS_PER_PAGE)
            
            try:
                students_page = paginator.page(page)
            except (PageNotAnInteger, EmptyPage):
                students_page = paginator.page(1)
            
            student_data = [{
                'id': s.id,
                'student_number': s.student_number,
                'name': s.full_name,
                'email': s.email,
                'field_of_study': s.field_of_study,
                'gpa': s.gpa,
                'status': s.status,
                'created_at': s.created_at.isoformat(),
                'updated_at': s.updated_at.isoformat(),
            } for s in students_page]
            
            return Response({
                'students': student_data,
                'page': page,
                'total_pages': paginator.num_pages,
                'total_count': paginator.count
            })
        except Exception as e:
            logger.error(f"Students API GET error: {str(e)}")
            return Response(
                {"error": "Failed to retrieve students"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

    def post(self, request):
        """Create a new student."""
        try:
            form = StudentForm(request.data)
            if form.is_valid():
                student = form.save()
                logger.info(f"User {request.user} created student via API: {student.student_number}")
                return Response({
                    'message': 'Student created successfully',
                    'student_id': student.id
                }, status=status.HTTP_201_CREATED)
            else:
                return Response(
                    {'errors': form.errors},
                    status=status.HTTP_400_BAD_REQUEST
                )
        except Exception as e:
            logger.error(f"Students API POST error: {str(e)}")
            return Response(
                {"error": "Failed to create student"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class CustomPasswordResetView(PasswordResetView):
    """Custom password reset view with enhanced error handling."""
    
    def send_mail(self, subject, email_template_name, context, from_email, to_email, **kwargs):
        try:
            subject = "EduTrack - Password Reset Request"
            message = f"""
Hello,

You requested a password reset for your EduTrack account.

Click the link below to reset your password:
{context['protocol']}://{context['domain']}{context['path']}

This link will expire in 24 hours.

If you did not request this, please ignore this email.

Best regards,
EduTrack Team
            """
            send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [to_email], fail_silently=False)
            logger.info(f"Password reset email sent to: {to_email}")
        except Exception as e:
            logger.error(f"Failed to send password reset email to {to_email}: {str(e)}")
            raise
