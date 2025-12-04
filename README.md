# Daily Inspiration Hub

A production-ready full-stack application featuring a Flask REST API backend with Azure AD authentication and a Next.js frontend with professional UI design.

## Features

- **Azure AD Authentication**: Secure authentication using Microsoft Azure Active Directory
- **REST API**: Flask-based backend with versioned API endpoints
- **Modern Frontend**: Next.js 14 with TypeScript and Tailwind CSS
- **Content Aggregation**: Daily facts, comedy quotes, and random Unsplash images
- **Security**: Rate limiting, input validation, security headers, and JWT validation
- **Docker Support**: Full containerization with Docker Compose
- **Production Ready**: Health checks, logging, error handling, and monitoring

## Architecture

```
┌─────────────────┐         ┌──────────────────┐
│                 │         │                  │
│  Next.js        │◄───────►│  Flask API       │
│  Frontend       │  HTTP   │  Backend         │
│  (Port 3000)    │         │  (Port 5000)     │
│                 │         │                  │
└────────┬────────┘         └────────┬─────────┘
         │                           │
         │                           │
         ▼                           ▼
  ┌─────────────┐            ┌──────────────┐
  │  Azure AD   │            │  External    │
  │  MSAL Auth  │            │  APIs        │
  └─────────────┘            └──────────────┘
```

## Project Structure

```
.
├── backend/                  # Flask API
│   ├── app/
│   │   ├── __init__.py      # App factory
│   │   ├── config.py        # Configuration
│   │   ├── auth/            # Azure AD authentication
│   │   ├── api/v1/          # API endpoints
│   │   ├── services/        # Business logic
│   │   ├── middleware/      # Security middleware
│   │   └── utils/           # Utilities
│   ├── Dockerfile
│   ├── requirements.txt
│   └── run.py               # Entry point
├── frontend/                # Next.js App
│   ├── src/
│   │   ├── app/            # Pages and layouts
│   │   ├── components/     # React components
│   │   ├── services/       # API client
│   │   ├── lib/            # Auth configuration
│   │   └── types/          # TypeScript types
│   ├── Dockerfile
│   ├── package.json
│   └── next.config.js
└── docker-compose.yml       # Orchestration
```

## Prerequisites

- Docker and Docker Compose
- Azure AD tenant with app registration
- (Optional) Unsplash API key for images

## Quick Start

### 1. Azure AD Configuration

1. Register an application in Azure AD:
   - Go to Azure Portal → Azure Active Directory → App registrations
   - Click "New registration"
   - Set redirect URI: `http://localhost:3000`
   - Note the Application (client) ID and Directory (tenant) ID

2. Configure authentication:
   - Under "Authentication", enable "ID tokens"
   - Add redirect URIs for your environments

3. (Optional) Create a client secret:
   - Under "Certificates & secrets", create a new client secret
   - Copy the secret value immediately

### 2. Environment Setup

Copy and configure environment variables:

```bash
cp .env.example .env
```

Edit `.env` with your Azure AD credentials:

```env
AZURE_AD_TENANT_ID=your-tenant-id
AZURE_AD_CLIENT_ID=your-client-id
AZURE_AD_CLIENT_SECRET=your-client-secret
FLASK_SECRET_KEY=your-random-secret-key
UNSPLASH_ACCESS_KEY=your-unsplash-key (optional)
```

### 3. Run Application

Build and start with Docker Compose:

```bash
docker-compose up --build
```

Or using the Makefile:

```bash
make build
make up
```

Access the application:
- Frontend: http://localhost:3000
- Backend API: http://localhost:5000
- Health Check: http://localhost:5000/health

## API Endpoints

### Public Endpoints

- `GET /health` - Health check (no authentication)
- `GET /` - API information

### Authenticated Endpoints

All `/api/v1/*` endpoints require Azure AD Bearer token:

- `GET /api/v1/content` - Get all content (fact, quote, image)
- `GET /api/v1/content/fact` - Get daily fact only
- `GET /api/v1/content/quote` - Get comedy quote only
- `GET /api/v1/content/image` - Get random image only

### Example Request

```bash
curl -H "Authorization: Bearer YOUR_TOKEN" \
  http://localhost:5000/api/v1/content
```

## Security Features

### Backend Security

- **Azure AD JWT Validation**: All API endpoints validate Azure AD tokens
- **Rate Limiting**: 60 requests per minute per IP (configurable)
- **Security Headers**: X-Content-Type-Options, X-Frame-Options, CSP, HSTS
- **Input Sanitization**: Request data validation and sanitization
- **CORS**: Configurable allowed origins
- **Non-root User**: Docker containers run as non-root

### Frontend Security

- **MSAL Authentication**: Official Microsoft authentication library
- **Token Management**: Secure token storage in sessionStorage
- **Content Security Policy**: Strict CSP headers
- **XSS Protection**: React's built-in XSS protection

## Development

### Local Backend Development

```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python run.py
```

### Local Frontend Development

```bash
cd frontend
npm install
npm run dev
```

## Available Commands

```bash
make help           # Show available commands
make build          # Build Docker images
make up             # Start services
make down           # Stop services
make logs           # View logs
make clean          # Clean containers and volumes
make health         # Check service health
make backend-shell  # Open backend shell
make frontend-shell # Open frontend shell
```

## Deployment

See SECURITY.md for production deployment checklist and security best practices.

## Troubleshooting

### Authentication Issues

1. Verify Azure AD configuration
2. Check redirect URIs match exactly
3. Ensure client ID and tenant ID are correct

### API Connection Issues

1. Verify CORS settings
2. Check `NEXT_PUBLIC_API_URL` environment variable
3. Ensure backend is healthy: `curl http://localhost:5000/health`

### Docker Issues

```bash
# Rebuild without cache
docker-compose build --no-cache

# View logs
docker-compose logs -f

# Restart services
make restart
```

## Tech Stack

**Backend:**
- Flask 3.0
- Azure AD / MSAL
- PyJWT
- Gunicorn

**Frontend:**
- Next.js 14
- React 18
- TypeScript
- Tailwind CSS
- Azure MSAL React

**Infrastructure:**
- Docker
- Docker Compose

## License

MIT
