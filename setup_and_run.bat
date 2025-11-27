@echo off
echo.
echo ===================================
echo   Library Management System Setup
echo ===================================
echo.

echo [1/6] Installing required packages...
pip install Django>=5.1.0 graphene-django>=3.2.0

echo.
echo [2/6] Creating database migrations for books app...
python manage.py makemigrations books

echo.
echo [3/6] Creating all migrations...
python manage.py makemigrations

echo.
echo [4/6] Applying all migrations...
python manage.py migrate

echo.
echo [5/6] Creating sample books...
python manage.py create_sample_books

echo.
echo [6/6] Starting development server...
echo.
echo ===================================
echo   Setup Complete!
echo ===================================
echo.
echo Access your application at:
echo   Web Interface: http://127.0.0.1:8000/
echo   GraphQL: http://127.0.0.1:8000/graphql/
echo   Admin: http://127.0.0.1:8000/admin/
echo.
echo Press Ctrl+C to stop the server
echo.

python manage.py runserver