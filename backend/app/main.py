"""
Main FastAPI application.

Initializes the application, sets up dependencies, loads seed data,
and configures middleware.
"""

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.cache import CacheManager
from app.repositories import MessageRepository
from app.services import MessageService, AIAnalysisService
from app.routers import messages as messages_router
from app.data import get_seed_messages
from app.exceptions import ApplicationException

# Configure logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=settings.LOG_LEVEL,
)
logger = logging.getLogger(__name__)

# Global instances (will be initialized in startup event)
cache_manager: CacheManager = None
message_repository: MessageRepository = None
message_service: MessageService = None
ai_analysis_service: AIAnalysisService = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Manage application lifecycle: startup and shutdown.

    Args:
        app: FastAPI application
    """
    # Startup
    logger.info("=== APPLICATION STARTUP ===")
    logger.info(f"{settings.APP_NAME} v{settings.APP_VERSION}")
    settings.log_config()

    global cache_manager, message_repository, message_service, ai_analysis_service

    # Initialize cache
    cache_manager = CacheManager(
        max_size=settings.CACHE_MAX_SIZE, ttl=settings.CACHE_TTL_SECONDS
    )
    logger.info(
        f"Cache initialized: max_size={settings.CACHE_MAX_SIZE}, "
        f"ttl={settings.CACHE_TTL_SECONDS}s"
    )

    # Initialize repository with cache
    message_repository = MessageRepository(cache_manager=cache_manager)
    logger.info("Repository initialized")

    # Initialize service
    message_service = MessageService(repository=message_repository)
    logger.info("Service initialized")

    # Initialize AI analysis service
    ai_analysis_service = AIAnalysisService(cache_manager=cache_manager)
    logger.info("AI Analysis Service initialized")

    # Set services in router
    messages_router.set_service(message_service)
    messages_router.set_ai_service(ai_analysis_service)

    # Load seed data
    seed_messages = get_seed_messages()
    for msg in seed_messages:
        try:
            message_repository.create(msg)
        except ValueError:
            # Message already exists, skip
            pass
    logger.info(f"Loaded {len(seed_messages)} seed messages")

    # Log cache stats
    cache_stats = cache_manager.get_stats()
    logger.info(f"Cache stats: {cache_stats}")

    logger.info("=== APPLICATION READY ===\n")

    yield  # Application is running

    # Shutdown
    logger.info("\n=== APPLICATION SHUTDOWN ===")
    logger.info("Cleaning up resources...")
    if cache_manager:
        cache_stats = cache_manager.get_stats()
        logger.info(f"Final cache stats: {cache_stats}")
    logger.info("=== GOODBYE ===")


def create_app() -> FastAPI:
    """Create and configure FastAPI application.

    Returns:
        Configured FastAPI application
    """
    app = FastAPI(
        title=settings.APP_NAME,
        version=settings.APP_VERSION,
        description="AI-Powered Support Triage Dashboard Backend",
        lifespan=lifespan,
    )

    # CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # In production, restrict this
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Include routers
    app.include_router(messages_router.router)

    # Health check endpoint
    @app.get("/health", tags=["health"])
    async def health_check():
        """Health check endpoint.

        Returns:
            Health status
        """
        return {"status": "healthy"}

    # Stats endpoint
    @app.get("/stats", tags=["stats"])
    async def get_stats():
        """Get application statistics.

        Returns:
            Application statistics including message counts and cache performance
        """
        stats = {
            "app_name": settings.APP_NAME,
            "app_version": settings.APP_VERSION,
        }

        if message_service:
            stats["messages"] = message_service.get_stats()

        if cache_manager:
            stats["cache"] = cache_manager.get_stats()

        return stats

    # Exception handler for ApplicationException
    @app.exception_handler(ApplicationException)
    async def application_exception_handler(
        request: Request, exc: ApplicationException
    ):
        """Handle application exceptions.

        Args:
            request: HTTP request
            exc: ApplicationException

        Returns:
            JSON error response
        """
        logger.error(f"Application exception: {exc.message}")
        return JSONResponse(
            status_code=exc.status_code,
            content={"detail": exc.message},
        )

    # Global exception handler
    @app.exception_handler(Exception)
    async def global_exception_handler(request: Request, exc: Exception):
        """Handle unexpected exceptions.

        Args:
            request: HTTP request
            exc: Exception

        Returns:
            JSON error response
        """
        logger.error(f"Unexpected exception: {str(exc)}", exc_info=True)
        return JSONResponse(
            status_code=500,
            content={"detail": "Internal server error"},
        )

    return app


# Create the FastAPI application
app = create_app()

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "app.main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG,
        log_level=settings.LOG_LEVEL.lower(),
    )
