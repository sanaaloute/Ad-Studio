# Ad Studio - AI Ad Banner Generator Platform

A full-stack SaaS platform for creating professional ad banners with AI-powered suggestions. Built with FastAPI, Next.js, PostgreSQL, and OpenAI.

## 🚀 Features

- **User Authentication**: Secure JWT-based authentication system
- **Template Library**: 15+ pre-designed banner templates
- **Live Preview**: Real-time banner preview as you edit
- **AI Suggestions**: Generate creative headlines, subheadlines, and CTAs using OpenAI
- **Image Upload**: Add product images to your banners
- **Customization**: Adjust colors, text, and layout
- **Export**: Download banners as PNG files
- **Modern UI**: Beautiful, responsive interface built with Tailwind CSS and shadcn/ui

## 📋 Prerequisites

- Docker and Docker Compose
- OpenAI API key (for AI suggestions)
- Node.js 18+ (for local development)
- Python 3.11+ (for local development)

## 🛠️ Quick Start with Docker

1. **Clone the repository** (if applicable) or navigate to the project directory

2. **Set up environment variables**

   Create a `backend/.env` file:
   ```env
   DATABASE_URL=postgresql://postgres:postgres@db:5432/adstudio
   SECRET_KEY=your-secret-key-change-in-production-min-32-chars
   OPENAI_API_KEY=your-openai-api-key-here
   ```

3. **Start the services**

   ```bash
   docker-compose up --build
   ```

   This will start:
   - PostgreSQL database on port 5432
   - FastAPI backend on port 8000
   - Next.js frontend on port 3000

4. **Seed the database with templates**

   In a new terminal:
   ```bash
   docker-compose exec backend python seed_templates.py
   ```

5. **Access the application**

   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Docs: http://localhost:8000/docs

## 🏗️ Project Structure

```
Ad-Studio/
├── backend/
│   ├── app/
│   │   ├── api/          # API route handlers
│   │   ├── models/       # SQLAlchemy models
│   │   ├── schemas/      # Pydantic schemas
│   │   ├── services/     # Business logic (AI, banner rendering)
│   │   ├── utils/        # Utilities (auth, security)
│   │   └── main.py       # FastAPI application
│   ├── alembic/          # Database migrations
│   ├── requirements.txt  # Python dependencies
│   ├── Dockerfile        # Backend Docker image
│   └── seed_templates.py # Template seeding script
├── frontend/
│   ├── app/              # Next.js app router pages
│   ├── components/       # React components
│   ├── lib/              # Utilities and stores
│   ├── package.json      # Node dependencies
│   └── Dockerfile        # Frontend Docker image
└── docker-compose.yml    # Docker orchestration
```

## 🔧 Local Development (Without Docker)

### Backend Setup

1. **Navigate to backend directory**
   ```bash
   cd backend
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up PostgreSQL database**
   - Create a database named `adstudio`
   - Update `DATABASE_URL` in `.env` file

5. **Run migrations**
   ```bash
   alembic upgrade head
   ```

6. **Seed templates**
   ```bash
   python seed_templates.py
   ```

7. **Start the server**
   ```bash
   uvicorn app.main:app --reload
   ```

### Frontend Setup

1. **Navigate to frontend directory**
   ```bash
   cd frontend
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Set environment variables**
   Create a `.env.local` file:
   ```env
   NEXT_PUBLIC_API_URL=http://localhost:8000
   ```

4. **Start development server**
   ```bash
   npm run dev
   ```

## 📡 API Endpoints

### Authentication
- `POST /auth/register` - Register a new user
- `POST /auth/login` - Login and get JWT token
- `GET /auth/me` - Get current user info

### Templates
- `GET /templates` - List all templates
- `GET /templates/{id}` - Get template by ID

### AI Suggestions
- `POST /ai/suggestions` - Generate AI-powered banner text suggestions

### Banner Export
- `POST /banner/export` - Export banner as PNG

## 🎨 Frontend Pages

- `/login` - User login
- `/register` - User registration
- `/dashboard` - Template selection
- `/editor/[id]` - Banner editor with live preview
- `/upgrade` - Upgrade to Pro (placeholder)

## 🔐 Environment Variables

### Backend (.env)
- `DATABASE_URL` - PostgreSQL connection string
- `SECRET_KEY` - JWT secret key (min 32 characters)
- `OPENAI_API_KEY` - OpenAI API key for AI suggestions

### Frontend (.env.local)
- `NEXT_PUBLIC_API_URL` - Backend API URL

## 🧪 Testing

### Backend API
Visit http://localhost:8000/docs for interactive API documentation (Swagger UI).

### Test User Flow
1. Register a new account at `/register`
2. Login at `/login`
3. Browse templates on `/dashboard`
4. Create a banner in `/editor/[id]`
5. Generate AI suggestions
6. Export your banner

## 🐛 Troubleshooting

### Database Connection Issues
- Ensure PostgreSQL is running
- Check `DATABASE_URL` in `.env`
- Verify database exists: `createdb adstudio`

### AI Suggestions Not Working
- Verify `OPENAI_API_KEY` is set correctly
- Check OpenAI API quota/credits
- Review backend logs for errors

### Frontend Can't Connect to Backend
- Verify `NEXT_PUBLIC_API_URL` matches backend URL
- Check CORS settings in `backend/app/main.py`
- Ensure backend is running on port 8000

### Docker Issues
- Stop existing containers: `docker-compose down`
- Rebuild images: `docker-compose build --no-cache`
- Check logs: `docker-compose logs backend` or `docker-compose logs frontend`

## 📝 Notes

- The AI service uses OpenAI's GPT-4o-mini model. Fallback suggestions are provided if the API fails.
- Banner rendering uses Pillow (PIL) for image composition.
- JWT tokens expire after 30 days.
- The upgrade page is a placeholder - Stripe integration is not implemented.

## 🚧 Future Enhancements

- [ ] Stripe payment integration
- [ ] More banner templates
- [ ] Advanced text positioning controls
- [ ] Font selection
- [ ] Banner history/saved projects
- [ ] Team collaboration features
- [ ] Analytics dashboard

## 📄 License

This project is provided as-is for educational and development purposes.

## 👥 Support

For issues or questions, please check the logs and ensure all environment variables are correctly set.

---

**Built with ❤️ using FastAPI, Next.js, and OpenAI**

