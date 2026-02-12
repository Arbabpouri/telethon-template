from app.services.user_service import UserService

user_service = UserService()

async def not_banned(user_id: int) -> bool:
    return user_service.is_banned(telegram_user_id=user_id)

