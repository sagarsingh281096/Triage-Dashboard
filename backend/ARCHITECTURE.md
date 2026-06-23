# Backend Architecture

## Folder Structure Explanation

```
backend/
├── app/
│   ├── main.py                  # FastAPI app initialization, middleware, startup/shutdown
│   │
│   ├── routers/
│   │   └── messages.py          # HTTP route handlers for messages endpoints
│   │
│   ├── services/
│   │   └── message_service.py   # Business logic layer (validation, orchestration)
│   │
│   ├── models/
│   │   ├── message.py           # Pydantic models for request/response contracts
│   │   └── enums.py             # Enums for MessageStatus, Category, Priority
│   │
│   ├── repositories/
│   │   └── message_repository.py # Data access layer (abstraction over storage)
│   │
│   ├── data/
│   │   └── seed_data.py         # Sample message data for initialization
│   │
│   ├── cache/
│   │   └── cache_manager.py     # TTL-based caching layer (replaceable with Redis)
│   │
│   ├── config/
│   │   ├── settings.py          # Configuration from environment variables
│   │   └── constants.py         # Application constants
│   │
│   └── exceptions/
│       └── custom_exceptions.py # Custom exception classes for error handling
│
├── requirements.txt             # Python dependencies
└── README.md                    # Backend setup and API documentation
```

## Why Each Folder Exists

### `routers/`
- **Purpose**: HTTP endpoint handlers
- **Responsibility**: Receive requests, call services, return responses
- **Why**: Separates HTTP concerns from business logic. Easy to test independently

### `services/`
- **Purpose**: Business logic orchestration
- **Responsibility**: Validate input, apply business rules, coordinate repositories
- **Why**: Core logic stays independent of FastAPI and storage. Reusable across different transports (API, CLI, etc.)

### `models/`
- **Purpose**: Data contracts and validation
- **Responsibility**: Define request/response schemas with Pydantic, define enums
- **Why**: Single source of truth for data structure. Type safety. Easy to validate and document

### `repositories/`
- **Purpose**: Data persistence abstraction
- **Responsibility**: CRUD operations on in-memory storage
- **Why**: Storage layer is isolated. Can swap in-memory → SQLite → PostgreSQL without changing services

### `data/`
- **Purpose**: Seed data initialization
- **Responsibility**: Provide sample messages for application startup
- **Why**: Decouples sample data from repository logic. Easy to manage and update test data

### `cache/`
- **Purpose**: Performance optimization layer
- **Responsibility**: Cache frequently accessed data with TTL
- **Why**: Reduces repository calls. Designed to support Redis later. Transparent to services

### `config/`
- **Purpose**: Configuration management
- **Responsibility**: Load and store settings from environment variables
- **Why**: No hardcoded secrets. Easy to support multiple environments (dev, test, prod)

### `exceptions/`
- **Purpose**: Centralized error definitions
- **Responsibility**: Custom exception classes for domain errors
- **Why**: Consistent error handling. Controllers can catch specific exceptions

---

## Data Flow

```
HTTP Request
    ↓
Router (app/routers/messages.py)
    ↓
Service (app/services/message_service.py) ← applies business logic
    ↓
Repository (app/repositories/message_repository.py) ← with Cache checks
    ↓
In-Memory Store (or later: Database)
    ↓
Response back through Service → Router → HTTP Response
```

## Design Principles Applied

1. **Separation of Concerns**: Each layer has a single responsibility
2. **Dependency Inversion**: Services depend on abstractions (interfaces), not concrete implementations
3. **Easy to Extend**: New features can be added without modifying existing layers
4. **Testability**: Each layer can be tested independently
5. **Scalability**: Repository and cache can be upgraded independently
