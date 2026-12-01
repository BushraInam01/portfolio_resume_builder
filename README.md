# Portfolio & Resume Builder

A Django-based web application that allows users to create, customize, manage, and share professional portfolios and resumes.

Users can build their professional profiles, manage education and work experience, showcase projects and skills, connect with other users, receive skill endorsements, and download resumes as PDF files.

## Features

### Authentication
- Custom email-based user authentication
- User registration and login
- Case-insensitive email login
- Case-insensitive email uniqueness validation
- Logout functionality
- Password change and password reset
- Protected user dashboards
- Secure access to user-specific resources

### Portfolio Management
- Create and manage personal portfolios
- Add and update education details
- Manage work experience
- Showcase personal and professional projects
- Add and manage technical skills
- Public portfolio with a custom URL slug
- Control portfolio visibility
- Owner-specific portfolio management

### Portfolio Customization
- Multiple resume themes:
  - Classic
  - Modern
  - Minimal
  - Professional
- Custom accent color selection
- Drag-and-drop portfolio section ordering
- Show or hide individual portfolio sections
- Section ordering and visibility reflected in public portfolios
- Section ordering and visibility reflected in resume previews and PDF exports

### Connections & Skill Endorsements
- Send and manage connection requests
- Accept, reject, cancel, and remove connections
- Discover public portfolios
- Endorse skills of accepted connections
- Prevent duplicate endorsements
- Validate connection and endorsement permissions

### Resume & PDF Export
- Resume preview
- Multiple resume templates
- Customizable resume appearance
- Download resume as PDF
- Print-friendly resume layout
- Consistent section ordering and visibility in resume output

### Portfolio Analytics
- Portfolio view counter
- Dashboard analytics
- Owner visits excluded from public portfolio view counts

## Technologies Used

- Python
- Django
- Django Class-Based Views (CBVs)
- Django Templates
- Django Forms
- SQLite
- HTML5
- CSS3
- HTMX
- SortableJS
- WeasyPrint
- django-colorfield
- Pillow
- python-dotenv
- SMTP Email Configuration

## Project Structure

```text
portfolio_resume_builder/
│
├── accounts/
│   ├── migrations/
│   └── ...
│
├── connections/
├── endorsements/
├── portfolios/
├── resumes/
├── config/
│
├── templates/
│   ├── accounts/
│   ├── portfolios/
│   ├── connections/
│   └── resumes/
│
├── static/
├── manage.py
├── requirements.txt
├── .env.example
└── .gitignore
```

## Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/BushraInam01/portfolio_resume_builder.git
```

### 2. Navigate to the Project

```bash
cd portfolio_resume_builder
```

### 3. Create a Virtual Environment

```bash
python3 -m venv venv
```

### 4. Activate Virtual Environment

```bash
source venv/bin/activate
```

### 5. Install WeasyPrint System Dependencies (Ubuntu / WSL)

WeasyPrint requires system libraries for PDF generation.

```bash
sudo apt update
sudo apt install -y libpango-1.0-0 libharfbuzz0b libpangoft2-1.0-0 libharfbuzz-subset0
```

### 6. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 7. Configure Environment Variables

Copy the example environment file:

```bash
cp .env.example .env
```

Generate a secure Django secret key:

```bash
python3 -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Open `.env` and configure your environment variables.

#### Local Development Configuration

For local development, use:

```env
DJANGO_SECRET_KEY=your-development-secret-key
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1
DJANGO_EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
```

With the console email backend, emails are displayed in the terminal instead of being sent through an SMTP server.

#### Production Configuration

For production, use:

```env
DJANGO_SECRET_KEY=your-secure-production-secret-key
DJANGO_DEBUG=False
DJANGO_ALLOWED_HOSTS=your-domain.com
```

Do not configure the console email backend in production.

When `DJANGO_DEBUG=False` and no custom `DJANGO_EMAIL_BACKEND` is provided, the project uses Django's SMTP email backend by default.

### 8. Configure SMTP Email

For production email delivery, add the following settings to `.env`:

```env
EMAIL_HOST=your-smtp-host
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_USE_SSL=False
EMAIL_HOST_USER=your-email@example.com
EMAIL_HOST_PASSWORD=your-email-app-password
DEFAULT_FROM_EMAIL=your-email@example.com
```

Replace the example values with the SMTP configuration provided by your email service provider.

**Important:**
- Use valid SMTP credentials.
- Some email providers require an app password instead of your regular account password.
- Keep SMTP credentials private.
- Never commit your `.env` file to Git.
- Do not use placeholder SMTP credentials in production.

SMTP configuration is used for email delivery, including password-reset emails.

### 9. Apply Database Migrations

```bash
python3 manage.py migrate
```

### 10. Create a Superuser

```bash
python3 manage.py createsuperuser
```

### 11. Run the Development Server

```bash
python3 manage.py runserver
```

Open the application:

http://127.0.0.1:8000/

## Running Tests

Run the complete test suite:

```bash
python3 manage.py test
```

Run account authentication tests:

```bash
python3 manage.py test accounts.tests
```

Run email migration upgrade tests:

```bash
python3 manage.py test accounts.test_migrations
```

Run connection tests:

```bash
python3 manage.py test connections
```

Additional project checks:

```bash
python3 manage.py check
```

Check migration consistency:

```bash
python3 manage.py makemigrations --check --dry-run
```

## Database Migration Notes

The project includes case-insensitive email uniqueness and normalization for existing user accounts.

During migration:
- Existing email addresses are normalized to lowercase.
- Case-insensitive duplicate email addresses are detected.
- If duplicate accounts are found, the migration stops with an explanatory error.
- Administrators must assign distinct, verified email addresses to affected accounts before retrying the migration.
- Existing accounts are not automatically deleted or merged.

## Security

Security considerations implemented in this project include:

- Custom email-based authentication
- Case-insensitive email login
- Case-insensitive email uniqueness validation
- Existing email normalization through database migrations
- Login-required access to protected views
- Portfolio ownership validation
- Owner-scoped data access
- Connection and endorsement authorization checks
- Server-side validation of section ordering and visibility
- CSRF protection
- Secure session cookie settings
- Environment-based secret key configuration
- Production-oriented HTTPS security settings
- Environment variables for SMTP credentials
- Exclusion of sensitive environment files from version control

## Future Improvements

- Login rate limiting
- Production database configuration
- Deployment and hosting
- Additional portfolio themes
- Enhanced portfolio analytics

---

This project is developed for educational and portfolio purposes.
