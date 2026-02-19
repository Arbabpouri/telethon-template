import argparse
from arq import cron
from telethon import TelegramClient
from app.infrastructure.logging.logger import get_logger
from app.infrastructure.telegram.bot_client import bot
from app.core.settings import settings
from app.workers.queue import REDIS_SETTINGS
from app.workers.tasks.send_message_to_user import send_message_to_user, forward_message_to_user
from app.workers.tasks.membership_check import membershop_checker

logger = get_logger(__name__)


parser = argparse.ArgumentParser()
parser.add_argument(
    "--session",
    "-s",
    type=str, 
    default="worker-session", 
    help="Telegram session string or path",
)
args = parser.parse_args()
SESSION_NAME = args.session


async def startup(ctx) -> None:
    logger.info("Worker is starting up...")
    bot.session = SESSION_NAME
    logger.info(f"Connecting to Telegram..., with session path: {bot.session}")
    await bot.connect()
    await bot.sign_in(bot_token=settings.bot_token.get_secret_value())
    logger.info("Connected to Telegram successfully.")
    ctx['bot'] = bot
    logger.info("Worker startup completed.")


async def shotdown(ctx) -> None:
    logger.info("Worker is shutting down...")
    bot: TelegramClient = ctx['bot']
    await bot.disconnect()
    logger.info(
        "Disconnected from Telegram successfully.\n"
        "Worker shutdown completed."
    )

    
class WorkerSettings:
    redis_settings = REDIS_SETTINGS
    functions = [
        send_message_to_user,
        forward_message_to_user,
    ]
    cron_jobs = [
        cron(membershop_checker, hour=None, minute=0, second=0, microsecond=0),
    ]
    retry_jobs = True
    job_timeout = 500
    on_startup = startup
    on_shutdown = shotdown
