# Quick Start Guide

## 🚀 Fastest Way to Get Started

### Option 1: Using Docker (Recommended)

1. **Clone/Navigate to the project directory**

2. **Create backend/.env file:**
   ```env
   DATABASE_URL=postgresql://postgres:postgres@db:5432/adstudio
   SECRET_KEY=your-secret-key-change-in-production-min-32-chars
   OPENAI_API_KEY=sk-your-actual-openai-api-key
   ```

3. **Run setup script:**
   - Linux/Mac: `bash setup.sh`
   - Windows: `setup.bat`

   Or manually:
   ```bash
   docker-compose up --build -d
   docker-compose exec backend python seed_templates.py
   ```

4. **Access the app:**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000/docs

### Option 2: Local Development

#### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

# Set up .env file with your database URL
# Run migrations
alembic upgrade head

# Seed templates
python seed_templates.py

# Start server
uvicorn app.main:app --reload
```

#### Frontend
```bash
cd frontend
npm install

# Create .env.local
echo "NEXT_PUBLIC_API_URL=http://localhost:8000" > .env.local

# Start dev server
npm run dev
```

## 📝 First Steps

1. **Register an account** at http://localhost:3000/register
2. **Login** at http://localhost:3000/login
3. **Browse templates** on the dashboard
4. **Create a banner** by clicking "Use Template"
5. **Generate AI suggestions** (requires OpenAI API key)
6. **Export your banner** as PNG

## 🔑 Getting OpenAI API Key

1. Go to https://platform.openai.com/
2. Sign up or login
3. Navigate to API Keys section
4. Create a new API key
5. Add it to `backend/.env` as `OPENAI_API_KEY`

## ⚠️ Common Issues

**Database connection error:**
- Ensure PostgreSQL is running
- Check DATABASE_URL in backend/.env

**AI suggestions not working:**
- Verify OPENAI_API_KEY is set
- Check you have API credits

**Frontend can't connect:**
- Ensure backend is running on port 8000
- Check NEXT_PUBLIC_API_URL in frontend/.env.local

**Docker issues:**
```bash
docker-compose down
docker-compose build --no-cache
docker-compose up -d
```

## 🎯 Next Steps

- Customize templates in `backend/seed_templates.py`
- Add more features to the editor
- Integrate Stripe for payments
- Deploy to production

