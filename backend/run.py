import uvicorn
from app.config.config import settings

if __name__ == "__main__":
    uvicorn.run(
        app="app.main:app",
        host=settings.APP_HOST,
        port=settings.APP_PORT,
        log_level=settings.APP_LOG_LEVEL,
        reload=settings.APP_RELOAD
    )
