from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient, APITestCase
from rest_framework import status
import json

from .models import Students, User
from .forms import StudentForm, CustomUserCreationForm

User = get_user_model()


class StudentModelTest(TestCase):
    """Test cases for Student model."""

    def setUp(self):
        """Create test data."""
        self.student = Students.objects.create(
            student_number=12345,
            first_name='John',
            last_name='Doe',
            email='john@example.com',
            field_of_study='Computer Science',
            gpa=3.5,
            status='active'
        )

    def test_student_creation(self):
        """Test student creation with all fields."""
        self.assertEqual(self.student.student_number, 12345)
        self.assertEqual(self.student.full_name, 'John Doe')
        self.assertEqual(self.student.status, 'active')

    def test_student_string_representation(self):
        """Test student __str__ method."""
        expected_str = 'John Doe (ID: 12345)'
        self.assertEqual(str(self.student), expected_str)

    def test_gpa_validation_high(self):
        """Test GPA validation with high value."""
        student = Students(
            student_number=12346,
            first_name='Jane',
            last_name='Smith',
            email='jane@example.com',
            field_of_study='Engineering',
            gpa=4.0,
            status='active'
        )
        student.full_clean()  # Should not raise error
        student.save()
        self.assertEqual(student.gpa, 4.0)

    def test_student_unique_email(self):
        """Test email uniqueness constraint."""
        with self.assertRaises(Exception):
            Students.objects.create(
                student_number=12346,
                first_name='Another',
                last_name='Student',
                email='john@example.com',  # Duplicate email
                field_of_study='Physics',
                gpa=3.0,
                status='active'
            )

    def test_student_status_choices(self):
        """Test status field choices."""
        self.assertEqual(self.student.status, 'active')
        self.student.status = 'graduated'
        self.student.save()
        self.student.refresh_from_db()
        self.assertEqual(self.student.status, 'graduated')

    def test_timestamps_fields(self):
        """Test created_at and updated_at fields."""
        self.assertIsNotNone(self.student.created_at)
        self.assertIsNotNone(self.student.updated_at)
        self.assertEqual(self.student.created_at, self.student.updated_at)


class UserModelTest(TestCase):
    """Test cases for User model."""

    def setUp(self):
        """Create test user."""
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123',
            email='test@example.com',
            role='student'
        )

    def test_user_creation(self):
        """Test user creation."""
        self.assertEqual(self.user.username, 'testuser')
        self.assertEqual(self.user.email, 'test@example.com')
        self.assertEqual(self.user.role, 'student')

    def test_user_string_representation(self):
        """Test user __str__ method."""
        expected_str = 'testuser (Student)'
        self.assertEqual(str(self.user), expected_str)

    def test_user_role_choices(self):
        """Test user role assignment."""
        admin_user = User.objects.create_user(
            username='admin',
            password='adminpass',
            role='admin'
        )
        self.assertEqual(admin_user.role, 'admin')


class StudentFormTest(TestCase):
    """Test cases for StudentForm."""

    def test_valid_form(self):
        """Test form with valid data."""
        form_data = {
            'student_number': 12345,
            'first_name': 'John',
            'last_name': 'Doe',
            'email': 'john@example.com',
            'field_of_study': 'Computer Science',
            'gpa': 3.5,
            'status': 'active'
        }
        form = StudentForm(data=form_data)
        self.assertTrue(form.is_valid())

    def test_gpa_validation_form(self):
        """Test GPA validation in form."""
        form_data = {
            'student_number': 12345,
            'first_name': 'John',
            'last_name': 'Doe',
            'email': 'john@example.com',
            'field_of_study': 'Computer Science',
            'gpa': 5.0,  # Invalid GPA
            'status': 'active'
        }
        form = StudentForm(data=form_data)
        self.assertFalse(form.is_valid())
        self.assertIn('gpa', form.errors)

    def test_name_validation_form(self):
        """Test name validation with invalid characters."""
        form_data = {
            'student_number': 12345,
            'first_name': 'John@123',  # Invalid characters
            'last_name': 'Doe',
            'email': 'john@example.com',
            'field_of_study': 'Computer Science',
            'gpa': 3.5,
            'status': 'active'
        }
        form = StudentForm(data=form_data)
        self.assertFalse(form.is_valid())
        self.assertIn('first_name', form.errors)

    def test_email_required(self):
        """Test that email is required."""
        form_data = {
            'student_number': 12345,
            'first_name': 'John',
            'last_name': 'Doe',
            'email': '',  # Empty email
            'field_of_study': 'Computer Science',
            'gpa': 3.5,
            'status': 'active'
        }
        form = StudentForm(data=form_data)
        self.assertFalse(form.is_valid())
        self.assertIn('email', form.errors)


class StudentViewsTest(TestCase):
    """Test cases for Student views."""

    def setUp(self):
        """Set up test client and users."""
        self.client = Client()
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123',
            role='student'
        )
        self.student = Students.objects.create(
            student_number=12345,
            first_name='John',
            last_name='Doe',
            email='john@example.com',
            field_of_study='Computer Science',
            gpa=3.5,
            status='active'
        )

    def test_index_view_redirect_not_logged_in(self):
        """Test that index view redirects unauthenticated users."""
        response = self.client.get(reverse('index'))
        self.assertEqual(response.status_code, 302)  # Redirect

    def test_index_view_logged_in(self):
        """Test index view for authenticated user."""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('index'))
        self.assertEqual(response.status_code, 200)
        self.assertIn('students', response.context)

    def test_add_student_form_get(self):
        """Test GET request to add student form."""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('add'))
        self.assertEqual(response.status_code, 200)
        self.assertIsInstance(response.context['form'], StudentForm)

    def test_add_student_form_post(self):
        """Test POST request to add student."""
        self.client.login(username='testuser', password='testpass123')
        form_data = {
            'student_number': 54321,
            'first_name': 'Jane',
            'last_name': 'Smith',
            'email': 'jane@example.com',
            'field_of_study': 'Engineering',
            'gpa': 3.8,
            'status': 'active'
        }
        response = self.client.post(reverse('add'), data=form_data)
        self.assertEqual(response.status_code, 302)  # Redirect after success
        self.assertTrue(Students.objects.filter(email='jane@example.com').exists())


class StudentAPITest(APITestCase):
    """Test cases for Student API endpoints."""

    def setUp(self):
        """Set up test data and client."""
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='apiuser',
            password='apipass123',
            role='student'
        )
        self.student = Students.objects.create(
            student_number=12345,
            first_name='John',
            last_name='Doe',
            email='john@example.com',
            field_of_study='Computer Science',
            gpa=3.5,
            status='active'
        )

    def test_register_api(self):
        """Test user registration API."""
        url = reverse('api-register')
        data = {
            'username': 'newuser',
            'password': 'newpass123',
            'email': 'newuser@example.com',
            'role': 'student'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_login_api(self):
        """Test user login API."""
        url = reverse('api-login')
        data = {
            'username': 'apiuser',
            'password': 'apipass123'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('access', response.data)
        self.assertIn('refresh', response.data)

    def test_login_api_invalid_credentials(self):
        """Test login API with invalid credentials."""
        url = reverse('api-login')
        data = {
            'username': 'apiuser',
            'password': 'wrongpass'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_students_api_authenticated(self):
        """Test students API endpoint with authentication."""
        # Create a token
        from rest_framework_simplejwt.tokens import RefreshToken
        refresh = RefreshToken.for_user(self.user)
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {refresh.access_token}')
        
        url = reverse('api-students')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('students', response.data)

    def test_students_api_unauthenticated(self):
        """Test students API endpoint without authentication."""
        url = reverse('api-students')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)


class AuthenticationTest(TestCase):
    """Test cases for authentication functionality."""

    def setUp(self):
        """Set up test client and user."""
        self.client = Client()
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123',
            role='student'
        )

    def test_login_page_access(self):
        """Test access to login page."""
        response = self.client.get(reverse('login-page'))
        self.assertEqual(response.status_code, 200)

    def test_login_valid_credentials(self):
        """Test login with valid credentials."""
        response = self.client.post(reverse('login-page'), {
            'username': 'testuser',
            'password': 'testpass123'
        })
        self.assertEqual(response.status_code, 302)  # Redirect after successful login

    def test_login_invalid_credentials(self):
        """Test login with invalid credentials."""
        response = self.client.post(reverse('login-page'), {
            'username': 'testuser',
            'password': 'wrongpass'
        })
        self.assertEqual(response.status_code, 200)  # Stay on login page


class IntegrationTest(TestCase):
    """Integration tests for complete workflows."""

    def setUp(self):
        """Set up test environment."""
        self.client = Client()
        self.admin_user = User.objects.create_superuser(
            username='admin',
            password='admin123',
            email='admin@example.com'
        )

    def test_complete_student_workflow(self):
        """Test complete student creation and retrieval workflow."""
        self.client.login(username='admin', password='admin123')
        
        # Add student
        form_data = {
            'student_number': 12345,
            'first_name': 'Integration',
            'last_name': 'Test',
            'email': 'integration@example.com',
            'field_of_study': 'Testing',
            'gpa': 3.9,
            'status': 'active'
        }
        response = self.client.post(reverse('add'), data=form_data)
        
        # Verify student was created
        self.assertTrue(Students.objects.filter(email='integration@example.com').exists())
        
        # Retrieve student list
        response = self.client.get(reverse('index'))
        self.assertEqual(response.status_code, 200)
        self.assertIn('students', response.context)

