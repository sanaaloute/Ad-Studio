#!/bin/bash

echo "🚀 Setting up Ad Studio..."

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first."
    exit 1
fi

# Check if Docker Compose is installed
if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose is not installed. Please install Docker Compose first."
    exit 1
fi

# Create backend .env if it doesn't exist
if [ ! -f backend/.env ]; then
    echo "📝 Creating backend/.env file..."
    cat > backend/.env << EOF
DATABASE_URL=postgresql://postgres:postgres@db:5432/adstudio
SECRET_KEY=$(openssl rand -hex 32)
OPENAI_API_KEY=your-openai-api-key-here
EOF
    echo "✅ Created backend/.env. Please update OPENAI_API_KEY with your actual key."
else
    echo "✅ backend/.env already exists"
fi

# Build and start services
echo "🏗️  Building Docker images..."
docker-compose build

echo "🚀 Starting services..."
docker-compose up -d

echo "⏳ Waiting for database to be ready..."
sleep 10

echo "🌱 Seeding database with templates..."
docker-compose exec -T backend python seed_templates.py

echo "✅ Setup complete!"
echo ""
echo "📱 Access the application:"
echo "   Frontend: http://localhost:3000"
echo "   Backend API: http://localhost:8000"
echo "   API Docs: http://localhost:8000/docs"
echo ""
echo "📝 Don't forget to update OPENAI_API_KEY in backend/.env"

