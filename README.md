# AI-Powered Support Triage Dashboard

A full-stack application for intelligent customer support message triage using AI analysis.

## 📋 Table of Contents

- [Project Overview](#project-overview)
- [Architecture](#architecture)
- [Getting Started](#getting-started)
- [Configuration](#configuration)
- [API Endpoints](#api-endpoints)
- [AI Modes](#ai-modes)
- [Folder Structure](#folder-structure)
- [Features](#features)
- [Assumptions](#assumptions)
- [Limitations](#limitations)
- [Troubleshooting](#troubleshooting)

---

## 🎯 Project Overview

### Problem
Customer support teams receive high volumes of diverse messages daily without a systematic way to prioritize and categorize them. Support agents must manually review each message to determine:
- What the issue is about (category: billing, technical, account, etc.)
- How urgent the issue is (priority: low, medium, high, urgent)
- What an appropriate response might be

This is time-consuming and error-prone, leading to inconsistent support quality.

### Solution
An AI-powered triage dashboard that:
1. **Automatically analyzes** incoming customer messages
2. **Categorizes** messages into predefined categories
3. **Assigns priority levels** based on urgency and impact
4. **Generates suggested replies** for support agents to use or customize
5. **Supports mock AI mode** for testing without API keys
6. **Supports real AI** via OpenAI API for production use

### Key Features
✅ **Message Management**: View, search, filter, and manage customer messages  
✅ **AI Analysis**: One-click analysis of messages using either mock or OpenAI  
✅ **Smart Caching**: 5-minute cache for analysis results  
✅ **Mock Mode**: Fully functional without any API keys (default)  
✅ **Real AI Mode**: Optional OpenAI integration for production  
✅ **Error Resilience**: Automatic fallback to mock mode if OpenAI fails  
✅ **Prompt Injection Protection**: Safe handling of potentially malicious inputs  
✅ **Docker Ready**: Single command to run entire stack  

---

## 🏗️ Architecture

### High-Level Flow
```
┌─────────────────────────────────────┐
│       React Frontend                │
│  (Dashboard, Message Details)       │
└────────────────┬────────────────────┘
                 │
                 │ HTTP/REST
                 ▼
┌─────────────────────────────────────┐
│      FastAPI Backend                │
│  (Message CRUD, API Routes)         │
└────────────────┬────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────┐
│    Message Service Layer            │
│  (Business Logic, Validation)       │
└────────────────┬────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────┐
│    AI Analysis Service              │
│  (Caching, Provider Selection)      │
└────────────────┬────────────────────┘
                 │
         ┌───────┴───────┐
         ▼               ▼
    ┌────────┐      ┌──────────┐
    │  Mock  │      │ OpenAI   │
    │Provider│      │ Provider │
    └────────┘      └──────────┘
```

### Component Breakdown

**Frontend (React + Vite)**
- Dashboard: Lists all messages with search/filter
- Message Details: Shows full message with actions
- Analysis Panel: Displays AI analysis results
- Custom Hooks: `useMessages`, `useMessage`, `useAnalyzeMessage`
- API Layer: Centralized axios client for all backend calls

**Backend (FastAPI)**
- **Router**: HTTP endpoint definitions
- **Service**: Business logic and orchestration
- **Repository**: Data access layer
- **Cache**: TTL-based caching for performance
- **AI Module**: Provider abstraction for AI services
  - `base_provider.py`: Interface definition
  - `mock_provider.py`: Keyword-based analysis
  - `openai_provider.py`: OpenAI integration
  - `ai_factory.py`: Provider selection
- **Validators**: Schema validation for AI responses
- **Models**: Pydantic schemas for type safety

**AI Analysis Flow**
```
Message Text
     │
     ▼
[AI Analysis Service]
     │
     ├─→ Check Cache
     │     │
     │     ├─→ Hit: Return cached result
     │     └─→ Miss: Continue
     │
     ▼
[AI Factory]
     │
     ├─→ AI_MODE=mock → MockProvider
     └─→ AI_MODE=openai → OpenAIProvider
            │ (fallback if key missing)
            └─→ MockProvider
     │
     ▼
[AI Provider]
     │
     ├─→ Analyze message
     └─→ Generate structured response
     │
     ▼
[Validator]
     │
     ├─→ Check schema
     ├─→ Validate enums
     └─→ Return valid response or error
     │
     ▼
[Cache & Return]
```

---

## 🚀 Getting Started

### Prerequisites
- Docker and Docker Compose
- OR: Python 3.12+, Node.js 18+, npm

### Option 1: Docker (Recommended)

```bash
# Clone or download the project
cd "d:\path\to\Assignment"

# Copy environment template
cp .env.example .env

# Start all services
docker-compose up --build

# Application will be available at:
# Frontend: http://localhost:3000
# Backend API: http://localhost:8000
```

**First Run:**
- Backend will initialize with 8 sample messages
- Cache will be empty (first analysis call will take ~1-2 seconds)
- Subsequent analyses of same message will be instant (cached)

### Option 2: Local Development

**Backend:**
```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/Scripts/activate  # On Windows

# Install dependencies
pip install -r requirements.txt

# Set environment
$env:AI_MODE='mock'

# Run server
python -m uvicorn app.main:app --reload --port 8000
```

**Frontend:**
```bash
cd frontend

# Install dependencies
npm install

# Run dev server
npm run dev

# Application available at http://localhost:3000
```

---

## ⚙️ Configuration

All configuration is done via environment variables. See `.env.example` for all options.

### Core Settings

| Variable | Default | Options | Description |
|----------|---------|---------|-------------|
| `AI_MODE` | `mock` | `mock`, `openai` | AI provider to use |
| `OPENAI_API_KEY` | (empty) | Your API key | OpenAI API key (required if AI_MODE=openai) |
| `OPENAI_MODEL` | `gpt-3.5-turbo` | Any OpenAI model | Model to use for analysis |
| `AI_TIMEOUT_SECONDS` | `10` | 5-300 | Timeout for AI requests |
| `CACHE_TTL_SECONDS` | `300` | 60-3600 | How long to cache analysis (in seconds) |
| `LOG_LEVEL` | `INFO` | DEBUG, INFO, WARNING, ERROR | Logging verbosity |
| `BACKEND_PORT` | `8000` | Any free port | Backend server port |
| `FRONTEND_PORT` | `3000` | Any free port | Frontend server port |
| `VITE_API_URL` | `http://localhost:8000` | Any URL | Backend URL for frontend |

### Environment Setup

**Using .env file with Docker Compose:**
```bash
# Copy template
cp .env.example .env

# Edit with your settings
# nano .env (or open in editor)

# docker-compose will automatically load .env
docker-compose up --build
```

**Using environment variables directly:**
```bash
export AI_MODE=openai
export OPENAI_API_KEY=sk-...
docker-compose up --build
```

---

## 🤖 AI Modes

### Mock Mode (Default - No API Key Required)

**Activation:**
```bash
# In .env or environment
AI_MODE=mock
```

**How It Works:**
- Keyword-based classification
- Deterministic output (same input → same output)
- No external API calls
- Instant responses

**Example:**
```bash
# Request
curl -X POST http://localhost:8000/messages/msg_001/analyze

# Response
{
  "summary": "I was charged twice this month and nobody is responding. Please refund immediately.",
  "category": "billing",
  "priority": "urgent",
  "suggested_reply": "[PRIORITY] Thank you for reporting this. We'll investigate the billing issue and get back to you shortly."
}
```

**Categories Supported:**
- `billing`: Payment, charges, refunds
- `technical`: Bugs, features, performance
- `account`: Login, access, authentication
- `security`: Breaches, hacks, unauthorized access
- `complaint`: Angry customers, dissatisfaction
- `general`: Questions, how-to requests
- `other`: Anything else

**Priority Levels:**
- `low`: Standard issues
- `medium`: Issues needing attention
- `high`: Important issues
- `urgent`: Critical, needs immediate action

### OpenAI Mode (Production)

**Activation:**
```bash
# In .env
AI_MODE=openai
OPENAI_API_KEY=sk-...
OPENAI_MODEL=gpt-3.5-turbo
```

**How It Works:**
- Uses OpenAI GPT API
- Structured JSON output
- Validates response schema
- Falls back to mock if API fails or key missing

**Getting API Key:**
1. Visit https://platform.openai.com/account/api-keys
2. Create new API key
3. Add to `.env`: `OPENAI_API_KEY=sk-...`

**Costs:**
- gpt-3.5-turbo: ~$0.0005 per message (~500 analyses = $0.25)
- gpt-4: ~$0.015 per message (more accurate but costlier)

**Rate Limits:**
- Free trial: 3 requests/minute
- Paid: 3,500 requests/minute
- App handles rate limits gracefully

---

## 📡 API Endpoints

All endpoints return JSON. Base URL: `http://localhost:8000`

### Messages

#### GET /messages
List all messages, optionally filtered by status.

**Query Parameters:**
- `status` (optional): `pending` or `reviewed`

**Example:**
```bash
curl http://localhost:8000/messages
curl "http://localhost:8000/messages?status=pending"
```

**Response:**
```json
[
  {
    "id": "msg_001",
    "customer_name": "John Doe",
    "email": "john@example.com",
    "text": "I was charged twice...",
    "status": "pending",
    "created_at": "2026-06-20T10:30:00Z",
    "updated_at": "2026-06-20T10:30:00Z"
  }
]
```

---

#### GET /messages/{id}
Get a single message by ID.

**Example:**
```bash
curl http://localhost:8000/messages/msg_001
```

**Response:**
```json
{
  "id": "msg_001",
  "customer_name": "John Doe",
  "email": "john@example.com",
  "text": "I was charged twice...",
  "status": "pending",
  "created_at": "2026-06-20T10:30:00Z",
  "updated_at": "2026-06-20T10:30:00Z"
}
```

---

#### POST /messages
Create a new message.

**Request Body:**
```json
{
  "customer_name": "Jane Doe",
  "email": "jane@example.com",
  "text": "I cannot login to my account"
}
```

**Example:**
```bash
curl -X POST http://localhost:8000/messages \
  -H "Content-Type: application/json" \
  -d '{
    "customer_name": "Jane Doe",
    "email": "jane@example.com",
    "text": "I cannot login to my account"
  }'
```

**Response:** (201 Created)
```json
{
  "id": "msg_009",
  "customer_name": "Jane Doe",
  "email": "jane@example.com",
  "text": "I cannot login to my account",
  "status": "pending",
  "created_at": "2026-06-23T10:30:00Z",
  "updated_at": "2026-06-23T10:30:00Z"
}
```

---

#### PUT /messages/{id}
Update a message.

**Request Body (all fields optional):**
```json
{
  "status": "reviewed",
  "customer_name": "New Name",
  "email": "new@example.com",
  "text": "Updated message"
}
```

**Example:**
```bash
curl -X PUT http://localhost:8000/messages/msg_001 \
  -H "Content-Type: application/json" \
  -d '{"status": "reviewed"}'
```

---

#### DELETE /messages/{id}
Delete a message.

**Example:**
```bash
curl -X DELETE http://localhost:8000/messages/msg_001
```

**Response:** (204 No Content)

---

#### POST /messages/{id}/review
Mark a message as reviewed.

**Example:**
```bash
curl -X POST http://localhost:8000/messages/msg_001/review
```

**Response:**
```json
{
  "id": "msg_001",
  "customer_name": "John Doe",
  "email": "john@example.com",
  "text": "I was charged twice...",
  "status": "reviewed",
  "created_at": "2026-06-20T10:30:00Z",
  "updated_at": "2026-06-23T11:00:00Z"
}
```

---

#### POST /messages/{id}/analyze
Analyze a message with AI.

**Example:**
```bash
curl -X POST http://localhost:8000/messages/msg_001/analyze
```

**Response:**
```json
{
  "summary": "Customer reports duplicate charge and demands immediate refund.",
  "category": "billing",
  "priority": "urgent",
  "suggested_reply": "[PRIORITY] We are investigating the duplicate charge and will update you shortly."
}
```

**Behavior:**
- First call: Takes 1-2 seconds (initializes AI service)
- Subsequent calls for same message: <100ms (cached)
- Cache expires after 5 minutes (configurable via `CACHE_TTL_SECONDS`)
- Failed OpenAI requests automatically fallback to mock mode

---

### System

#### GET /health
Health check endpoint.

**Response:**
```json
{"status": "healthy"}
```

---

#### GET /stats
Get application statistics.

**Response:**
```json
{
  "app_name": "Support Triage Dashboard",
  "app_version": "1.0.0",
  "messages": {
    "total": 8,
    "pending": 5,
    "reviewed": 3
  },
  "cache": {
    "hits": 12,
    "misses": 5,
    "total_requests": 17,
    "hit_rate": "70.59%",
    "cache_size": 4
  }
}
```

---

## 📁 Folder Structure

```
Assignment/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py                 # FastAPI app initialization
│   │   ├── ai/                     # AI analysis module
│   │   │   ├── ai_factory.py       # Provider selection
│   │   │   ├── providers/          # AI implementations
│   │   │   ├── prompts/            # Prompt templates
│   │   │   └── validators/         # Response validation
│   │   ├── cache/                  # Caching layer
│   │   ├── config/                 # Configuration
│   │   ├── data/                   # Seed data
│   │   ├── exceptions/             # Custom exceptions
│   │   ├── models/                 # Pydantic schemas
│   │   ├── repositories/           # Data access layer
│   │   ├── routers/                # API endpoints
│   │   └── services/               # Business logic
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .dockerignore
│
├── frontend/
│   ├── src/
│   │   ├── api/                    # API abstraction
│   │   ├── components/             # React components
│   │   ├── hooks/                  # Custom hooks
│   │   ├── pages/                  # Page components
│   │   ├── styles/                 # Global styles
│   │   ├── utils/                  # Utility functions
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── package.json
│   ├── vite.config.js
│   ├── Dockerfile
│   └── .env
│
├── docker-compose.yml              # Docker orchestration
├── .env.example                    # Configuration template
├── .gitignore                      # Git ignore rules
├── README.md                       # This file
└── APPROACH.md                     # Engineering explanation
```

---

## ✨ Features

### Message Management
- ✅ View all messages in a searchable list
- ✅ View full message details
- ✅ Search messages by customer name or email
- ✅ Filter by status (pending/reviewed)
- ✅ Mark messages as reviewed
- ✅ Delete messages
- ✅ Create new messages (optional)

### AI Analysis
- ✅ One-click message analysis
- ✅ Categorizes into 7 categories
- ✅ Assigns priority level
- ✅ Generates suggested reply
- ✅ Works in mock or OpenAI mode
- ✅ Graceful error handling
- ✅ Results cached for 5 minutes

### Performance
- ✅ TTL-based caching
- ✅ Cache hit tracking
- ✅ Efficient API design
- ✅ Minimal data transfer

### Security
- ✅ No hardcoded secrets
- ✅ Prompt injection protection
- ✅ Schema validation
- ✅ Enum validation
- ✅ Non-root Docker containers
- ✅ Safe error messages (no stack traces exposed)

---

## 📝 Assumptions

1. **Single User**: Application assumes single support team, no multi-user authentication
2. **In-Memory Storage**: Messages stored in-memory (not persisted to disk)
3. **Sample Data**: Application initializes with 8 sample messages on startup
4. **Cache Scope**: Cache is per-instance, not distributed (suitable for single container)
5. **Message Format**: Customer messages are plain text, not HTML
6. **AI Provider**: OpenAI provider assumes gpt-3.5-turbo or compatible API format
7. **Timeout**: All AI requests timeout after 10 seconds (configurable)
8. **Network**: Docker services communicate via internal network bridge

---

## ⚠️ Limitations

1. **No Database**: Messages are not persisted - they're lost on restart
   - *Solution for production: Add PostgreSQL service to docker-compose*

2. **No Authentication**: No user login or access control
   - *Solution: Add JWT-based auth middleware*

3. **No Audit Log**: No history of who reviewed which message
   - *Solution: Log to database with timestamps and user IDs*

4. **No Batch Analysis**: Can only analyze one message at a time
   - *Solution: Add background job queue (Celery, RQ)*

5. **In-Memory Cache**: Cache is lost on restart
   - *Solution: Use Redis instead of cachetools*

6. **Synchronous Analysis**: UI blocks while waiting for analysis
   - *Solution: Use async job queue and polling*

7. **No Rate Limiting**: No protection against API abuse
   - *Solution: Add rate limiter middleware*

8. **Mock Provider Limitations**: Keyword-based analysis is simplistic
   - *Accuracy trade-off: Mock mode works well for obvious categories but may misclassify edge cases*

---

## 🔧 Troubleshooting

### Issue: "Connection refused" when accessing frontend
**Solution:** 
```bash
# Check if backend is running
docker ps

# Check backend logs
docker logs support-triage-backend

# Verify port 8000 is not in use
netstat -an | findstr :8000
```

### Issue: "Cannot GET /messages" - 404 error
**Solution:**
```bash
# Backend may not be ready yet
docker logs support-triage-backend

# Wait for "Application startup complete"
docker-compose up  # Check logs in real time
```

### Issue: AI analysis always returns mock result
**Solution:**
```bash
# Check AI_MODE setting
docker exec support-triage-backend printenv | findstr AI_MODE

# Check if OpenAI API key is set
docker exec support-triage-backend printenv | findstr OPENAI_API_KEY

# If using OpenAI, check backend logs for errors
docker logs support-triage-backend | findstr -i openai
```

### Issue: Docker image build fails
**Solution:**
```bash
# Clear cache and rebuild
docker-compose down
docker system prune -a
docker-compose up --build
```

### Issue: "port 8000 is already in use"
**Solution:**
```bash
# Change port in .env
echo "BACKEND_PORT=8001" >> .env

# Rebuild and restart
docker-compose down
docker-compose up --build
```

### Issue: Changes to code not reflected in Docker
**Solution:**
```bash
# Rebuild images (not just containers)
docker-compose up --build

# Or force rebuild
docker-compose down
docker image rm support-triage-backend:latest
docker-compose up --build
```

---

## 📞 Support

For issues or questions:
1. Check logs: `docker logs <container-name>`
2. Verify configuration: Check `.env` file against `.env.example`
3. Test API directly: Use curl or Postman
4. Check application README and APPROACH.md for design decisions

---

## 📄 License

This is a coding assignment project. Use as needed for evaluation purposes.

---

**Created:** 2026-06-23  
**Version:** 1.0.0  
**Status:** Ready for submission
