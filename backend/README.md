# Support Triage Dashboard - Backend

## Overview

FastAPI-based backend for the AI-Powered Support Triage Dashboard. Provides REST APIs for managing customer support messages with in-memory storage and TTL-based caching.

## Architecture

The backend follows clean architecture principles with the following layers:

```
HTTP Request
    ↓
Router (HTTP handling)
    ↓
Service (Business logic)
    ↓
Repository (Data access) ← Cache layer
    ↓
In-Memory Store (currently, upgradeable to database)
```

### Folder Structure

- **routers/**: HTTP endpoint handlers
- **services/**: Business logic and orchestration
- **models/**: Pydantic request/response schemas
- **repositories/**: Data access abstraction layer
- **cache/**: TTL-based caching with automatic expiration
- **config/**: Configuration management from environment variables
- **exceptions/**: Centralized error handling
- **data/**: Seed data initialization

## Setup

### Prerequisites

- Python 3.12+
- pip

### Installation

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Set environment variables** (optional):
   ```bash
   export DEBUG=false
   export LOG_LEVEL=INFO
   export CACHE_MAX_SIZE=1000
   export CACHE_TTL_SECONDS=300
   export AI_MODE=mock
   ```

3. **Run the server**:
   ```bash
   python -m uvicorn app.main:app --host 0.0.0.0 --port 8000
   ```

   Or with auto-reload in development:
   ```bash
   python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
   ```

## API Endpoints

### Health Check

- **GET** `/health`
  - Returns: `{"status": "healthy"}`

### Statistics

- **GET** `/stats`
  - Returns application statistics including message counts and cache performance

### Messages

#### Create Message
- **POST** `/messages`
- Request body:
  ```json
  {
    "customer_name": "John Doe",
    "email": "john@example.com",
    "text": "I have a billing question..."
  }
  ```
- Response: `MessageResponse` (201 Created)

#### Get All Messages
- **GET** `/messages`
- Query parameters:
  - `status` (optional): `pending` or `reviewed`
- Response: List of `MessageResponse` objects (200 OK)

#### Get Message by ID
- **GET** `/messages/{message_id}`
- Response: `MessageResponse` (200 OK)
- Errors:
  - 404 Not Found if message doesn't exist

#### Update Message
- **PUT** `/messages/{message_id}`
- Request body (all fields optional):
  ```json
  {
    "customer_name": "Updated Name",
    "email": "updated@example.com",
    "text": "Updated message text",
    "status": "reviewed"
  }
  ```
- Response: `MessageResponse` (200 OK)

#### Delete Message
- **DELETE** `/messages/{message_id}`
- Response: 204 No Content

#### Mark Message as Reviewed
- **POST** `/messages/{message_id}/review`
- Response: `MessageResponse` (200 OK)

### Message Response Model

```json
{
  "id": "msg_001",
  "customer_name": "Rahul Sharma",
  "email": "rahul@example.com",
  "text": "I was charged twice this month...",
  "status": "pending",
  "created_at": "2026-06-20T10:30:00Z",
  "updated_at": "2026-06-20T10:30:00Z"
}
```

### Status Codes

- **200 OK**: Successful GET/PUT request
- **201 Created**: Successful POST request
- **204 No Content**: Successful DELETE request
- **400 Bad Request**: Validation error
- **404 Not Found**: Resource not found
- **500 Internal Server Error**: Unexpected error

## Data Storage

Currently uses **in-memory storage** with automatic seed data initialization. All 8 sample messages are loaded on startup.

### Seed Messages

The application includes 8 sample messages covering:
1. Billing issue
2. Login/account problem
3. Angry complaint
4. Feature request
5. Technical bug
6. Refund request
7. Security concern
8. General question

## Caching

- **Cache Type**: TTL (Time To Live) with automatic expiration
- **Default TTL**: 300 seconds (5 minutes)
- **Default Max Size**: 1000 items
- **Cached Keys**:
  - Single message by ID: `message_{id}`
  - All messages list: `all_messages_all`, `all_messages_pending`, `all_messages_reviewed`

### Cache Invalidation

- **Automatic**: Entries expire after TTL
- **On Mutation**: Cache is invalidated after create/update/delete operations

### Cache Statistics

Available via `/stats` endpoint:
```json
{
  "cache": {
    "hits": 42,
    "misses": 8,
    "total_requests": 50,
    "hit_rate": "84.00%",
    "cache_size": 12
  }
}
```

## Configuration

Configuration is managed through environment variables (see `.env.example`).

### Key Settings

| Variable | Default | Description |
|----------|---------|-------------|
| `DEBUG` | `false` | Enable debug mode |
| `HOST` | `0.0.0.0` | Server host |
| `PORT` | `8000` | Server port |
| `LOG_LEVEL` | `INFO` | Logging level |
| `CACHE_MAX_SIZE` | `1000` | Max cache entries |
| `CACHE_TTL_SECONDS` | `300` | Cache expiration time |
| `AI_MODE` | `mock` | AI service mode (future use) |

## Error Handling

All errors return JSON responses with detail messages:

```json
{
  "detail": "Message not found: msg_999"
}
```

Custom exceptions are caught and converted to HTTP responses with appropriate status codes.

## Assumptions

1. **In-Memory Storage**: Data is not persisted. Restarting the server resets all data.
2. **No Database**: Current implementation uses in-memory storage for simplicity. Can be upgraded to SQLite or PostgreSQL without changing service layer.
3. **No Authentication**: Messages are not restricted by user. Open API for now.
4. **Seed Data**: Sample messages are loaded on startup.
5. **No Rate Limiting**: No request rate limiting is implemented.
6. **Simple Caching**: TTLCache is sufficient for single-instance deployment. For distributed systems, upgrade to Redis.
7. **Email Validation**: Basic format validation only (contains @ and .).
8. **Soft Delete Not Required**: Messages are hard-deleted.

## Future Enhancements

1. **Database Integration**: Add SQLite/PostgreSQL support
2. **Authentication**: Add user accounts and API key authentication
3. **Rate Limiting**: Add rate limit middleware
4. **Audit Logging**: Track who reviewed which messages
5. **AI Integration**: Connect to OpenAI/Anthropic for message analysis
6. **Redis Caching**: Replace TTLCache with Redis for distributed deployments
7. **Unit Tests**: Add comprehensive test coverage
8. **API Documentation**: Add detailed OpenAPI/Swagger documentation
9. **Batch Operations**: Support bulk message operations
10. **Search**: Full-text search on message content

## Dependencies

- **FastAPI**: Modern async web framework
- **Uvicorn**: ASGI server
- **Pydantic**: Data validation and serialization
- **cachetools**: Lightweight caching library

## Testing

To manually test endpoints:

```bash
# Get all messages
curl http://localhost:8000/messages

# Get a specific message
curl http://localhost:8000/messages/msg_001

# Create a message
curl -X POST http://localhost:8000/messages \
  -H "Content-Type: application/json" \
  -d '{"customer_name":"Test","email":"test@test.com","text":"Test message"}'

# Mark as reviewed
curl -X POST http://localhost:8000/messages/msg_001/review

# Get stats
curl http://localhost:8000/stats
```

## Logging

Logs are printed to console with format:
```
%(asctime)s - %(name)s - %(levelname)s - %(message)s
```

Adjust `LOG_LEVEL` environment variable to control verbosity.

## Troubleshooting

### ModuleNotFoundError

Ensure you're in the correct directory and have installed dependencies:
```bash
pip install -r requirements.txt
```

### Port Already in Use

Change the port:
```bash
python -m uvicorn app.main:app --port 8001
```

### Cache Not Working

Check cache statistics via `/stats`. If hit rate is 0%, cache may be disabled. Verify `CACHE_MAX_SIZE > 0`.

---

**Backend Foundation Complete** ✅

This is a clean, extensible foundation ready for AI integration and database upgrades.
