from telethon import TelegramClient
from app.bot.core.settings import settings

class _BotClient:

    def __init__(self):
        self._client: TelegramClient = TelegramClient(
            session=settings.session_path.get_secret_value(),
            api_id=settings.api_id,
            api_hash=settings.api_hash.get_secret_value(),
        )

    async def start(self) -> TelegramClient:
        self._client = self._client.start(bot_token=settings.bot_token.get_secret_value())
        return self._client

    @property
    def client(self) -> TelegramClient:
        return self._client

bot: TelegramClient = _BotClient()
