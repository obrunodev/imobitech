# Imobitech

Modern real estate management system developed with Django 6, HTMX, AlpineJS and Bootstrap 5.

## 🚀 Technologies

- **Backend**: Django 6.0+
- **Frontend**: Bootstrap 5.3+, HTMX 2.0+, AlpineJS 3.13+
- **Package Manager**: uv for Python package management
- **Structure**: Apps in `apps/` folder, shared BaseModel

## 📋 Prerequisites

- Python 3.12+
- uv (Python package manager)

## 🛠️ Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd imobitech
```

2. Install dependencies with uv:
```bash
uv sync
```

3. Copy environment file:
```bash
cp .env.example .env
```

4. Run migrations:
```bash
uv run python manage.py migrate
```

5. Create superuser (optional):
```bash
uv run python manage.py createsuperuser
```

6. Start development server:
```bash
uv run python manage.py runserver
```

7. Access the application at http://localhost:8000

## 📁 Project Structure

```
imobitech/
├── apps/
│   ├── core/          # Shared functionality
│   └── imoveis/       # Property management
├── static/
│   ├── css/
│   ├── js/
│   └── vendor/        # Frontend libraries
├── templates/
│   └── base.html      # Base template
├── imobitech/         # Django Settings
├── manage.py
└── pyproject.toml     # Dependencies and uv configuration
```

## 🎯 Features

- ✅ Django 6 base structure
- ✅ Responsive template with Bootstrap 5
- ✅ HTMX and AlpineJS integration
- ✅ Core app with BaseModel
- ✅ Property listing (demo)
- ✅ Modern and minimalist design

## 🚀 Useful Commands

### Development
```bash
# Start server
uv run python manage.py runserver

# Create migrations
uv run python manage.py makemigrations

# Apply migrations
uv run python manage.py migrate

# Django shell
uv run python manage.py shell

# Collect static files
uv run python manage.py collectstatic
```

### Code Quality
```bash
# Format code with black
uv run black .

# Check lint with ruff
uv run ruff check .

# Type checking with mypy
uv run mypy .
```

## 📝 Next Steps

- [ ] Implement data models (Property, Client, Contract)
- [ ] Authentication and user profiles
- [ ] Complete CRUD for properties
- [ ] Advanced search system
- [ ] External API integrations
- [ ] Custom admin dashboard

## 📄 License

This project is licensed under the MIT License.
