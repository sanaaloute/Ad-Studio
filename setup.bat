@echo off
echo 🚀 Setting up Ad Studio...

REM Check if Docker is installed
where docker >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo ❌ Docker is not installed. Please install Docker first.
    exit /b 1
)

REM Check if Docker Compose is installed
where docker-compose >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo ❌ Docker Compose is not installed. Please install Docker Compose first.
    exit /b 1
)

REM Create backend .env if it doesn't exist
if not exist "backend\.env" (
    echo 📝 Creating backend\.env file...
    (
        echo DATABASE_URL=postgresql://postgres:postgres@db:5432/adstudio
        echo SECRET_KEY=your-secret-key-change-in-production-min-32-chars
        echo OPENAI_API_KEY=your-openai-api-key-here
    ) > backend\.env
    echo ✅ Created backend\.env. Please update OPENAI_API_KEY with your actual key.
) else (
    echo ✅ backend\.env already exists
)

REM Build and start services
echo 🏗️  Building Docker images...
docker-compose build

echo 🚀 Starting services...
docker-compose up -d

echo ⏳ Waiting for database to be ready...
timeout /t 10 /nobreak >nul

echo 🌱 Seeding database with templates...
docker-compose exec -T backend python seed_templates.py

echo ✅ Setup complete!
echo.
echo 📱 Access the application:
echo    Frontend: http://localhost:3000
echo    Backend API: http://localhost:8000
echo    API Docs: http://localhost:8000/docs
echo.
echo 📝 Don't forget to update OPENAI_API_KEY in backend\.env

