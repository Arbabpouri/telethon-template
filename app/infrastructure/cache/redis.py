from redis import Redis
from app.core.settings import settings


redis_client = Redis().from_url(settings.redis_dsn)

if not redis_client.ping():
    raise ConnectionError(
        "Failed to connect to Redis, check your REDIS_DSN in .env file, and make sure Redis server is running."
        f"Current REDIS_DSN: {settings.redis_dsn}"
    )
