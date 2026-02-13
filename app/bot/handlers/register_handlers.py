from telethon import events
from app.bot.utils.filter import set_filter
from app.infrastructure.telegram.bot_client import bot
from app.bot.handlers.middleware import user_check
from app.bot.handlers.admin import dashboard as admin_dashboard
from app.bot.handlers.user import dashboard as user_dashboard

def register_all_handlers() -> None:
    
    # middleware handler
    bot.add_event_handler(
        callback=user_check.ensure_user_in_db_message, 
        event=events.NewMessage(func=lambda e: set_filter(event=e)),
    )
    bot.add_event_handler(
        callback=user_check.ensure_user_in_db_message, 
        event=events.CallbackQuery(func=lambda e: set_filter(event=e))
    )

    # admin handlers
    bot.add_event_handler(
        callback=admin_dashboard.cmd_admin, 
        event=events.NewMessage(incoming=True, func=lambda e: set_filter(event=e, is_admin=True))
    )


    # user handlers
    bot.add_event_handler(
        callback=user_dashboard.cmd_start, 
        event=events.NewMessage(incoming=True, func=lambda e: set_filter(event=e))
    )
