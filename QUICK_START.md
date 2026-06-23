# Quick Start & Testing Guide

## 🎯 One-Line Startup

```bash
docker-compose up --build
```

Then open:
- **Frontend:** http://localhost:3000
- **Backend API:** http://localhost:8000
- **API Docs:** http://localhost:8000/docs

---

## 📋 Detailed Setup Instructions

### Step 1: Prepare Environment

```bash
# Navigate to project directory
cd "path/to/Assignment"

# (Optional) Copy and customize environment
cp .env.example .env

# Review .env (default values work as-is)
cat .env
```

### Step 2: Start Docker Services

```bash
# Build and start all services
docker-compose up --build

# Expected output:
# - support-triage-backend: "Uvicorn running on http://0.0.0.0:8000"
# - support-triage-frontend: "Ready on http://localhost:3000"
```

### Step 3: Access Applications

**Frontend Dashboard:**
```
http://localhost:3000
```

**Backend API:**
```
http://localhost:8000
http://localhost:8000/docs  (Swagger documentation)
```

---

## 🧪 Testing Procedures

### Test 1: Backend Health Check

```bash
# Check backend is running
curl http://localhost:8000/health

# Expected response:
# {"status":"healthy"}
```

### Test 2: Get Messages

```bash
# List all messages
curl http://localhost:8000/messages

# Filter by pending status
curl "http://localhost:8000/messages?status=pending"

# Expected: Array of 8 messages
```

### Test 3: Analyze Message with Mock AI

```bash
# Analyze first message (billing issue)
curl -X POST http://localhost:8000/messages/msg_001/analyze

# Expected response:
{
  "summary": "I was charged twice this month and nobody is responding...",
  "category": "billing",
  "priority": "urgent",
  "suggested_reply": "[PRIORITY] Thank you for reporting this..."
}
```

### Test 4: Test All Message Categories

```bash
# msg_001 - Billing
curl -s -X POST http://localhost:8000/messages/msg_001/analyze | grep category

# msg_002 - Technical
curl -s -X POST http://localhost:8000/messages/msg_002/analyze | grep category

# msg_003 - Account
curl -s -X POST http://localhost:8000/messages/msg_003/analyze | grep category

# msg_004 - Complaint
curl -s -X POST http://localhost:8000/messages/msg_004/analyze | grep category

# msg_005 - Feature Request (general)
curl -s -X POST http://localhost:8000/messages/msg_005/analyze | grep category

# msg_006 - Refund (billing)
curl -s -X POST http://localhost:8000/messages/msg_006/analyze | grep category

# msg_007 - Security
curl -s -X POST http://localhost:8000/messages/msg_007/analyze | grep category

# msg_008 - General Question
curl -s -X POST http://localhost:8000/messages/msg_008/analyze | grep category
```

### Test 5: Cache Verification

First analysis (cache miss):
```bash
time curl -X POST http://localhost:8000/messages/msg_001/analyze

# Should take ~1-2 seconds
```

Second analysis (cache hit):
```bash
time curl -X POST http://localhost:8000/messages/msg_001/analyze

# Should be instant (<100ms)
```

### Test 6: Create New Message

```bash
curl -X POST http://localhost:8000/messages \
  -H "Content-Type: application/json" \
  -d '{
    "customer_name": "Test User",
    "email": "test@example.com",
    "text": "I cannot access my account"
  }'

# Expected: Created message with ID
```

### Test 7: Mark as Reviewed

```bash
curl -X POST http://localhost:8000/messages/msg_001/review

# Expected: Message returned with status: "reviewed"
```

### Test 8: Statistics Endpoint

```bash
curl http://localhost:8000/stats | python -m json.tool

# Expected: Cache stats, message counts, etc.
```

---

## 🌐 Frontend Testing

### Step 1: Open Dashboard
Navigate to http://localhost:3000

### Step 2: Verify Message List
- Should see 8 messages
- Should show message names and status

### Step 3: Select a Message
- Click on any message in the list
- Message details should load on the right

### Step 4: Test AI Analysis
- Click "Analyze with AI" button
- Should show loading state
- After 1-2 seconds, should display:
  - Summary
  - Category badge
  - Priority badge
  - Suggested reply

### Step 5: Test Re-Analysis
- Click "Re-analyze with AI"
- Should be instant (cached)

### Step 6: Test Search
- Type in search box
- List should filter in real-time

### Step 7: Test Filters
- Filter by "pending" status
- Should show only pending messages
- Filter by "reviewed" status
- Should show only reviewed messages

### Step 8: Mark as Reviewed
- Click "Mark as Reviewed"
- Message status should change to "reviewed"
- Message should move to reviewed filter

---

## 🔧 Configuration Testing

### Test: Mock Mode (Default)

```bash
# Default already uses mock mode
docker-compose up --build

# Verify in logs:
# "AI_MODE=mock"
# "MockProvider: Analyzing message"
```

### Test: OpenAI Mode (Optional)

```bash
# Edit .env
AI_MODE=openai
OPENAI_API_KEY=sk-your-actual-key

# Restart
docker-compose down
docker-compose up --build

# Verify in logs:
# "AI_MODE=openai"
# "OpenAIProvider initialized"
```

### Test: Missing OpenAI Key (Fallback)

```bash
# Set OpenAI mode without key
echo "AI_MODE=openai" >> .env
# Don't set OPENAI_API_KEY

# Start services
docker-compose up --build

# Should fallback to mock
# Logs should show: "Falling back to mock provider"
```

---

## 📊 Performance Testing

### Load Test: Multiple Analyses

```bash
# Create a simple load test script
for i in {1..10}; do
  echo "Request $i..."
  time curl -s -X POST http://localhost:8000/messages/msg_001/analyze > /dev/null
done

# First request: ~1-2 seconds
# Remaining requests: <100ms (cached)
```

### Cache Statistics

```bash
curl http://localhost:8000/stats | python -m json.tool

# Look for cache section:
# "cache": {
#   "hits": 9,
#   "misses": 1,
#   "hit_rate": "90.00%"
# }
```

---

## 🛑 Stopping Services

```bash
# Stop all services gracefully
docker-compose down

# Remove containers and volumes
docker-compose down -v

# Clean up images
docker-compose down --rmi all
```

---

## 📝 Logs & Debugging

### View Logs

```bash
# All services
docker-compose logs

# Backend only
docker-compose logs backend

# Frontend only
docker-compose logs frontend

# Follow logs in real-time
docker-compose logs -f

# Last 100 lines
docker-compose logs --tail=100
```

### Backend Logs Detail

```bash
# Watch backend startup
docker-compose logs -f backend | grep -i "startup\|error\|ai"
```

### Inspect Running Container

```bash
# Access backend container
docker exec -it support-triage-backend /bin/bash

# Check Python version
python --version

# Check installed packages
pip list | grep fastapi
```

---

## ✅ Verification Checklist

After starting docker-compose, verify:

- [ ] Backend container running: `docker ps | grep backend`
- [ ] Frontend container running: `docker ps | grep frontend`
- [ ] Health check passing: `curl http://localhost:8000/health`
- [ ] Messages API working: `curl http://localhost:8000/messages`
- [ ] Analysis working: `curl -X POST http://localhost:8000/messages/msg_001/analyze`
- [ ] Frontend loads: Open http://localhost:3000
- [ ] Message list visible on frontend
- [ ] AI Analysis button visible
- [ ] Can analyze messages from UI
- [ ] Results display correctly

---

## 🚨 Troubleshooting

### Port Already in Use

```bash
# Find process on port
lsof -i :8000  # macOS/Linux
netstat -ano | findstr :8000  # Windows

# Change port in .env
echo "BACKEND_PORT=8001" > .env

# Restart
docker-compose down
docker-compose up --build
```

### Container Won't Start

```bash
# Check logs
docker-compose logs backend

# Rebuild without cache
docker-compose down
docker system prune -a -f
docker-compose up --build
```

### Connection Refused

```bash
# Verify containers are healthy
docker ps -a

# Check network
docker network ls | grep Assignment
docker network inspect assignment_app-network

# Wait for backend health check
docker-compose up --build
# Wait for "Health check passed"
```

### API Returns 500 Error

```bash
# Check backend logs
docker-compose logs backend

# Verify environment variables
docker exec support-triage-backend env | grep AI_MODE

# Test specific endpoint
curl -v http://localhost:8000/messages/nonexistent
```

---

## 📄 Files to Review

- **README.md** - Full documentation
- **APPROACH.md** - Design decisions
- **VALIDATION_CHECKLIST.md** - Feature completeness
- **docker-compose.yml** - Container orchestration
- **.env.example** - Configuration options

---

## 🎉 You're Ready!

The application is now:
- ✅ Fully functional
- ✅ Docker-ready
- ✅ Well-documented
- ✅ Production-prepared
- ✅ Ready for submission

**Happy testing!**
