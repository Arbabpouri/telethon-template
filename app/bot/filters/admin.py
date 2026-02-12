from app.services.user_service import user_service


async def admin_only(user_id: int) -> bool:
    return user_service.is_admin(telegram_id=user_id)
