# EduTrack - Professional Student Management System

<div align="center">

![Version](https://img.shields.io/badge/version-2.0.0-blue.svg)
![Python](https://img.shields.io/badge/python-3.8%2B-green.svg)
![Django](https://img.shields.io/badge/django-4.2.13-darkgreen.svg)
![License](https://img.shields.io/badge/license-BSD-blue.svg)

A modern, enterprise-grade student management system built with Django, featuring REST API, JWT authentication, and comprehensive admin dashboard.

[Features](#features) • [Quick Start](#quick-start) • [Documentation](#documentation) • [API](#api) • [Contributing](#contributing)

</div>

---

## Overview

EduTrack is a powerful educational institution management system designed for modern educational environments. It streamlines student record management, provides secure authentication, and delivers a professional platform for educational administrators and staff.

### Key Highlights

- 🔐 **Enterprise Security**: JWT tokens, CSRF protection, SSL/HTTPS ready
- 📱 **Responsive Design**: Works seamlessly on desktop, tablet, and mobile
- 🔍 **Advanced Search**: Find students instantly with multi-field search
- 📊 **REST API**: Full RESTful API with Swagger documentation
- 📈 **Audit Trails**: Complete logging of all user actions
- 🎯 **Role-Based Access**: Admin, Teacher, and Student roles with specific permissions
- 🔄 **Data Validation**: Comprehensive form and API validation
- 📝 **Logging System**: Structured logging with file rotation

## Features

### 🔐 Authentication & Security

- ✅ JWT token-based authentication for API
- ✅ Session-based authentication for web interface
- ✅ Secure password reset via email
- ✅ Password strength validation
- ✅ CSRF protection on all forms
- ✅ Environment-based configuration (no hardcoded secrets)
- ✅ Security headers (HSTS, X-Frame-Options, etc.)

### 👥 User & Role Management

- ✅ Role-based access control (Admin, Teacher, Student)
- ✅ Custom user creation form
- ✅ User activation/deactivation
- ✅ Admin dashboard for user management
- ✅ Audit trails for all user actions

### 🎓 Student Management

- ✅ Complete CRUD operations
- ✅ Advanced search and filtering
- ✅ Pagination for large datasets
- ✅ Student status tracking (active, inactive, graduated, suspended)
- ✅ GPA management with validation
- ✅ Academic field categorization
- ✅ Timestamp tracking (created_at, updated_at)

### 📡 API Features

- ✅ RESTful API endpoints
- ✅ JWT token authentication
- ✅ Swagger/OpenAPI documentation
- ✅ Pagination and filtering
- ✅ Comprehensive error handling
- ✅ API versioning support

### 🔧 Admin Features

- ✅ Professional Django admin interface
- ✅ Advanced search and filtering
- ✅ Bulk actions
- ✅ Custom admin fields
- ✅ Read-only audit fields
- ✅ List display customization

### 📝 Developer Features

- ✅ Comprehensive logging
- ✅ Error tracking and reporting
- ✅ Easy deployment preparation
- ✅ Clean, maintainable code structure
- ✅ Full documentation
- ✅ API documentation

## Quick Start

### Prerequisites

- Python 3.8 or higher
- pip and virtualenv
- Git

### Installation

1. **Clone the repository**

```bash
git clone <repository-url>
cd EduTrack-main
```

2. **Create and activate virtual environment**

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

3. **Install dependencies**

```bash
pip install -r requirements.txt
```

4. **Configure environment**

```bash
cp .env.example .env
# Edit .env with your settings
```

5. **Setup database**

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
```

6. **Run development server**

```bash
python manage.py runserver
```

Access the application at `http://localhost:8000`

## Documentation

For detailed documentation, see [SETUP_GUIDE.md](SETUP_GUIDE.md) which includes:

- Detailed installation instructions
- Environment configuration
- Database setup
- API usage examples
- Production deployment guide
- Troubleshooting guide

## API

### Base URL

```
http://localhost:8000/
```

### Authentication API

```
POST /students/api/login/           - User login
POST /students/api/register/         - User registration
POST /api/token/                     - Obtain JWT token
POST /api/token/refresh/             - Refresh JWT token
```

### Student Management API

```
GET    /students/api/students/       - List all students (with pagination/search)
POST   /students/api/students/       - Create new student
GET    /students/api/admin-only/     - Admin-only endpoint
GET    /students/api/protected/      - Protected endpoint
```

### Web Interface

```
GET    /students/                    - View all students
GET    /students/add/                - Add student form
POST   /students/add/                - Submit new student
GET    /students/edit/<id>/          - Edit student form
POST   /students/edit/<id>/          - Submit student update
POST   /students/delete/<id>/        - Delete student
GET    /login-page/                  - Login form
GET    /logout/                      - Logout
```

### Documentation

```
GET    /api/docs/                    - Swagger UI
GET    /api/docs/redoc/              - ReDoc documentation
GET    /api/schema/                  - OpenAPI JSON schema
```

## Project Structure

```
EduTrack/
├── django_project/              # Main Django project
│   ├── settings.py             # Configuration (environment-based)
│   ├── urls.py                 # URL routing with API docs
│   ├── asgi.py / wsgi.py       # Server configuration
│   └── __init__.py
├── students/                    # Main application
│   ├── models.py              # Student and User models
│   ├── views.py               # Views and API endpoints
│   ├── forms.py               # Form definitions
│   ├── urls.py                # URL routing
│   ├── admin.py               # Admin configuration
│   ├── permissions.py         # Custom permissions
│   ├── migrations/            # Database migrations
│   ├── templates/             # HTML templates
│   └── static/                # CSS, JS, images
├── manage.py                   # Django management CLI
├── requirements.txt           # Python dependencies
├── .env.example              # Environment template
├── .gitignore                # Git ignore rules
├── README.md                 # This file
└── SETUP_GUIDE.md            # Detailed setup guide
```

## Technologies Used

### Backend

- **Django 4.2.13** - Web framework
- **Django REST Framework** - API development
- **SimpleJWT** - JWT authentication
- **drf-yasg** - Swagger/OpenAPI documentation
- **django-environ** - Environment management
- **Pillow** - Image processing

### Frontend

- **Bootstrap 5** - Responsive UI framework
- **HTML5** - Markup
- **CSS3** - Styling
- **JavaScript** - Interactivity

### Database

- **SQLite** (development)
- **PostgreSQL/MySQL** (production recommended)

### Tools & Services

- **Git** - Version control
- **Docker** - Containerization (optional)
- **Gunicorn** - Production WSGI server (optional)

## Configuration

### Environment Variables

See `.env.example` for all required variables:

```env
DEBUG=False
SECRET_KEY=your-secret-key
ALLOWED_HOSTS=localhost,yourdomain.com
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
```

## Production Deployment

Before deploying to production:

1. ✅ Set up PostgreSQL database
2. ✅ Configure `DEBUG=False`
3. ✅ Use strong `SECRET_KEY`
4. ✅ Configure `ALLOWED_HOSTS`
5. ✅ Set up SSL certificate
6. ✅ Use Gunicorn/uWSGI server
7. ✅ Configure reverse proxy (Nginx)
8. ✅ Set up monitoring and logging
9. ✅ Configure email backend
10. ✅ Set up automated backups

See [SETUP_GUIDE.md](SETUP_GUIDE.md) for detailed production deployment guide.

## Logging

Logs are stored in `logs/edutrack.log` with:

- Automatic rotation after 5MB
- Multiple log levels (DEBUG, INFO, WARNING, ERROR)
- Structured format for easy parsing
- Separate loggers for Django and application code

## Security

EduTrack implements industry best practices:

- Environment-based configuration
- HTTPS/SSL ready
- CSRF protection
- SQL injection prevention
- XSS attack prevention
- Password strength validation
- JWT token rotation
- Audit logging
- Rate limiting ready

## API Response Format

### Success Response

```json
{
  "message": "Operation successful",
  "data": {
    "id": 1,
    "name": "John Doe",
    "email": "john@example.com"
  }
}
```

### Error Response

```json
{
  "error": "Descriptive error message",
  "status_code": 400
}
```

## Testing

To run tests:

```bash
python manage.py test
```

## Contributing

We welcome contributions! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Make your changes
4. Write or update tests
5. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
6. Push to the branch (`git push origin feature/AmazingFeature`)
7. Open a Pull Request

## License

This project is licensed under the BSD License - see the [LICENSE](LICENSE) file for details.

## Support

For support and questions:

- 📧 Email: info@edutrack.com
- 💬 Issues: [GitHub Issues](https://github.com/sadegh/edutrack/issues)
- 📖 Documentation: [SETUP_GUIDE.md](SETUP_GUIDE.md)

## Changelog

### Version 2.0.0 (Current)

- ✨ Added REST API with Swagger documentation
- ✨ JWT authentication implementation
- ✨ Advanced search and pagination
- ✨ Comprehensive logging system
- 🔐 Security enhancements (environment-based config)
- 📊 Audit trails with timestamps
- 🎨 Professional admin interface
- 📱 Responsive design improvements

### Version 1.0.0

- Initial release
- Basic CRUD operations
- User authentication
- Password reset

## Acknowledgments

- Django community for the amazing framework
- Bootstrap for responsive design
- All contributors who have helped make this project better

---

<div align="center">

**[Back to top](#edutrack---professional-student-management-system)**

Last updated: January 2024 | Maintained with ❤️

</div>

    source venv/bin/activate

4. **Install dependencies:**

   ```bash
   pip install -r requirements.txt

   ```

5. **Run migrations:**

   ```bash
   python manage.py makemigrations
    python manage.py migrate

   ```

6. **Create a superuser:**

   ```bash
   python manage.py createsuperuser

   ```

7. **Run the development server:**
   ```bash
   python manage.py runserver
   You can now access the project by visiting http://127.0.0.1:8000/.
   ```

## **Project Structure**

- **Access the application:** Open your browser and navigate to http://127.0.0.1:8000/.
- **Student Dashboard:** After logging in, you'll be redirected to the student dashboard at [http://127.0.0.1:8000/students/], where you can perform CRUD operations on student records.
- **Login:** Use the superuser credentials to log in.
  After logging in, you'll be redirected to the student management dashboard.
- **Logout:** Click the Logout button on the dashboard to return to the login page.
- **Password Reset:** If you forget your password, you can use the password reset feature.

  ## **Installation**

  ```bash
       EDUTRACK/
    │
    ├── django_project/             # Main project folder
    │   ├── __init__.py
    │   ├── asgi.py
    │   ├── settings.py             # Django settings
    │   ├── urls.py                 # Main URL configuration
    │   ├── wsgi.py
    │
    ├── students/                   # Application folder for student management
    │   ├── migrations/             # Database migrations
    │   ├── static/                 # Static files (CSS, JS, images)
    │   ├── templates/              # HTML templates
    │   │   ├── dj_add.html
    │   │   ├── dj_base.html
    │   │   ├── dj_edit.html
    │   │   ├── dj_index.html
    │   │   └── dj_login.html
    │   ├── admin.py                # Admin panel configuration
    │   ├── apps.py                 # App configuration
    │   ├── forms.py                # Forms for handling user inputs
    │   ├── models.py               # Database models for students
    │   ├── permissions.py          # Custom permissions for access control
    │   ├── urls.py                 # URL configuration for student app
    │   ├── views.py                # Views to handle business logic
    │   └── tests.py                # Unit tests
    │
    └── requirements.txt            # Python dependencies
  ```

## **Technologies Used**

- **Backend:**Django
- **Frontend:** HTML, CSS
- **Python 3** The programming language used to build this application.
- **Database:** SQLite (default with Django)
- **Authentication:** Django's built-in authentication system
- **Additional Libraries:** Django REST Framework (if applicable)

## **Contributing**

We welcome contributions to EDUTRACK! If you'd like to contribute, please fork the repository, create a new branch, and submit a pull request with your changes.

- Fork the repository.
- Create a new branch for your feature/bug fix.
- Commit your changes and push the branch.
- Submit a pull request with a detailed explanation of your changes.

## **License:**

This project is licensed under the MIT License - see the LICENSE file for details.
