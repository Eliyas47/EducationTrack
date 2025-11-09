# EduTrack - Professional Student Management System

## Overview
EduTrack is a modern, professional Django-based student management system with REST API support, JWT authentication, and comprehensive admin features.

## Project Improvements & Features

### 🔒 Security Enhancements
- **Environment-based Configuration**: All sensitive data moved to `.env` files (see `.env.example`)
- **Secret Key Management**: Use environment variables instead of hardcoded secrets
- **HTTPS Security**: Automatic HTTPS redirection and security headers in production
- **CSRF Protection**: Enabled by default
- **Password Security**: Strong password validation and JWT token rotation

### 📊 Database & Models
- **Audit Trail**: All records now have `created_at` and `updated_at` timestamps
- **Status Tracking**: Students can have different enrollment statuses (active, inactive, graduated, suspended)
- **Validation**: Database-level constraints and validators for data integrity
- **Indexing**: Optimized database queries with proper indexes

### 🔐 Authentication & Authorization
- **JWT Tokens**: Secure API authentication with token refresh capability
- **Role-Based Access**: Admin, Teacher, and Student roles
- **Custom Permissions**: `IsAdmin` and `IsTeacher` permission classes
- **Session Management**: Both session-based (web forms) and token-based (API) authentication
- **Password Reset**: Email-based password recovery system

### 🎯 API Features
- **RESTful Endpoints**: Well-designed API endpoints for all CRUD operations
- **API Documentation**: Swagger/OpenAPI documentation at `/api/docs/`
- **Pagination**: Automatic pagination for list endpoints (10 items per page)
- **Search Filtering**: Search students by name, ID, email, or field of study
- **Error Handling**: Comprehensive error responses with meaningful messages

### 📝 Form Validation
- **Advanced Validation**: Custom validators for names, GPA, and numeric fields
- **User-Friendly Messages**: Clear error messages for form validation failures
- **Email Uniqueness**: Prevents duplicate email addresses
- **GPA Validation**: Ensures GPA is within 0.0-4.0 range

### 📋 Logging & Monitoring
- **Structured Logging**: Rotating file-based logging system
- **Log Levels**: Different log levels for different components
- **Audit Trail**: All user actions are logged for security
- **Performance Monitoring**: Request/response logging for API endpoints

### 🎨 User Interface
- **Bootstrap 5**: Modern responsive design
- **Search & Filter**: Find students quickly with search functionality
- **Pagination**: Browse through large student lists efficiently
- **Success Messages**: Clear feedback on all operations
- **Form Controls**: Professional form styling and validation feedback

## Installation & Setup

### Prerequisites
- Python 3.8+
- pip package manager
- Virtual environment (recommended)

### Step 1: Clone & Environment Setup
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Environment Configuration
```bash
# Copy the example environment file
cp .env.example .env

# Edit .env with your settings:
# - Set DEBUG=False for production
# - Add your SECRET_KEY (generate one: python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())")
# - Configure email settings
# - Set ALLOWED_HOSTS for your domain
```

### Step 3: Database Setup
```bash
# Create migrations for new models
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser for admin access
python manage.py createsuperuser
```

### Step 4: Run Development Server
```bash
# Collect static files (required for production)
python manage.py collectstatic --noinput

# Run the development server
python manage.py runserver

# Access the application at http://localhost:8000
```

## API Documentation

### Available Endpoints

#### Authentication
- `POST /students/api/login/` - User login (returns JWT tokens)
- `POST /students/api/register/` - User registration
- `POST /api/token/` - Obtain JWT token
- `POST /api/token/refresh/` - Refresh JWT token
- `GET /students/logout/` - User logout

#### Student Management (Web)
- `GET /students/` - List all students (with search & pagination)
- `GET /students/<id>/` - View student details
- `GET /students/add/` - Add new student (form page)
- `POST /students/add/` - Submit new student
- `GET /students/edit/<id>/` - Edit student (form page)
- `POST /students/edit/<id>/` - Submit student update
- `POST /students/delete/<id>/` - Delete student

#### Student Management (API)
- `GET /students/api/students/` - List students (API)
- `POST /students/api/students/` - Create student (API)

#### Protected Resources
- `GET /students/api/admin-only/` - Admin-only endpoint
- `GET /students/api/protected/` - Protected endpoint (requires auth)

#### Documentation
- `GET /api/docs/` - Swagger API documentation
- `GET /api/docs/redoc/` - ReDoc API documentation
- `GET /api/schema/` - OpenAPI schema (JSON)

### API Request Examples

#### Login
```bash
curl -X POST http://localhost:8000/students/api/login/ \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "password"}'
```

#### Register
```bash
curl -X POST http://localhost:8000/students/api/register/ \
  -H "Content-Type: application/json" \
  -d '{"username": "newuser", "password": "secure_pass", "email": "user@example.com", "role": "student"}'
```

#### Get Students
```bash
curl -H "Authorization: Bearer YOUR_TOKEN" \
  http://localhost:8000/students/api/students/?page=1&q=john
```

#### Create Student
```bash
curl -X POST http://localhost:8000/students/api/students/ \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "student_number": 12345,
    "first_name": "John",
    "last_name": "Doe",
    "email": "john@example.com",
    "field_of_study": "Computer Science",
    "gpa": 3.5,
    "status": "active"
  }'
```

## Project Structure
```
EduTrack/
├── django_project/           # Main Django project settings
│   ├── settings.py          # Configuration (uses .env)
│   ├── urls.py              # URL routing
│   ├── asgi.py / wsgi.py    # Server config
├── students/                 # Main app
│   ├── models.py            # Student & User models
│   ├── views.py             # View logic
│   ├── forms.py             # Form definitions
│   ├── urls.py              # App URLs
│   ├── admin.py             # Admin configuration
│   ├── permissions.py       # Custom permissions
│   ├── migrations/          # Database migrations
│   ├── templates/           # HTML templates
│   └── static/              # CSS, JavaScript, images
├── manage.py                # Django management script
├── requirements.txt         # Python dependencies
├── .env.example            # Environment variables template
├── .gitignore              # Git ignore rules
└── README.md               # Project documentation
```

## Configuration Files

### .env File (Required)
Create a `.env` file based on `.env.example` with your settings:
```
DEBUG=False
SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=localhost,yourdomain.com
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
```

### settings.py
- All secrets should be in `.env`, not hardcoded
- Debug mode disabled in production
- Security headers enabled
- Logging configured with file rotation

## User Roles & Permissions

### Admin
- Full access to all features
- User management
- System configuration
- Audit logs

### Teacher
- View and manage students
- Generate reports
- View student performance

### Student
- View own profile
- Update own information
- Access learning materials

## Logging

Logs are automatically created in the `logs/` directory:
- `logs/edutrack.log` - Main application log
- Automatic rotation after 5MB
- Keeps last 5 backup files

## Production Deployment

### Before Going Live
1. ✅ Set `DEBUG=False` in `.env`
2. ✅ Generate a new `SECRET_KEY`
3. ✅ Set up proper `ALLOWED_HOSTS`
4. ✅ Configure email settings for notifications
5. ✅ Use PostgreSQL/MySQL instead of SQLite
6. ✅ Set up HTTPS with SSL certificate
7. ✅ Use a production WSGI server (Gunicorn, uWSGI)
8. ✅ Set up proper database backups
9. ✅ Configure a reverse proxy (Nginx)
10. ✅ Enable CSRF protection

### Database Migration (SQLite to PostgreSQL)
```bash
# Export data from SQLite
python manage.py dumpdata > data_backup.json

# Update DATABASE settings in .env
# Run migrations on new database
python manage.py migrate

# Load data
python manage.py loaddata data_backup.json
```

## Troubleshooting

### Common Issues

**Issue**: `Secret Key not found in environment`
- **Solution**: Create `.env` file with `SECRET_KEY` set

**Issue**: `Email not sending`
- **Solution**: Check email settings in `.env`, verify Gmail app password

**Issue**: `Static files not loading`
- **Solution**: Run `python manage.py collectstatic --noinput`

**Issue**: `Database errors after model changes`
- **Solution**: Run `python manage.py makemigrations` then `python manage.py migrate`

## Support & Documentation

- **Django Docs**: https://docs.djangoproject.com/
- **DRF Docs**: https://www.django-rest-framework.org/
- **JWT Docs**: https://django-rest-framework-simplejwt.readthedocs.io/

## License
This project is licensed under the BSD License.

## Contributing
For contributions and bug reports, please create an issue or pull request on the project repository.
