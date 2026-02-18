from telethon import events
from app.bot.utils.filter import set_filter
from app.infrastructure.telegram.bot_client import bot
from app.bot.handlers.middleware import user_check
from app.bot.handlers.admin import dashboard as admin_dashboard
from app.bot.handlers.client import dashboard as user_dashboard
from app.bot.handlers.admin import admin_managment
from app.services.user_service import user_service
from app.core.states import States

def register_all_handlers() -> None:
    
    # region middleware handler

    bot.add_event_handler(
        callback=user_check.ensure_user_in_db, 
        event=events.NewMessage(func=lambda e: set_filter(event=e)),
    )

    bot.add_event_handler(
        callback=user_check.ensure_user_in_db, 
        event=events.CallbackQuery(func=lambda e: set_filter(event=e))
    )
    
    # endregion
    
    # region back or cancel handlers
    
    # endregion

    # region admin handlers
    
    bot.add_event_handler(
        callback=admin_dashboard.admin_dashboard, 
        event=events.NewMessage(
            incoming=True, 
            func=lambda e: set_filter(
                event=e, 
                is_admin=True,
            )
        ) # TODO
    )
    
    bot.add_event_handler(
        callback=admin_managment.admin_management,
        event=events.NewMessage(
            incoming=True,
            func=lambda e: set_filter(e, is_admin=True)
        ) # TODO
    )

    bot.add_event_handler(
        callback=admin_managment.add_del_admin,
        event=events.NewMessage(
            incoming=True,
            func=lambda e: set_filter(e, is_admin=True)
        ) # TODO
    )
    
    # endregion

    # region user handlers
    
    bot.add_event_handler(
        callback=user_dashboard.user_dashboard, 
        event=events.NewMessage(incoming=True, func=lambda e: set_filter(event=e))
    )
    
    # endregion
    