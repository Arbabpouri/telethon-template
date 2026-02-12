from app.services.user_service import user_service


async def not_banned(user_id: int) -> bool:
    return user_service.is_banned(telegram_user_id=user_id)

