from telethon import events
from telethon.custom import Message
from app.infrastructure.telegram.bot_client import bot
from app.core.i18n import async_translate, _
from app.bot.keyboards.admin_panel import AdminManagment, BackToAdminManagment, AdminPanel
from app.infrastructure.logging.logger import get_logger
from app.services.user_service import user_service
from app.core.states import States
from app.constants.text_common import Messages

logger = get_logger(__file__)


async def admin_management(event: Message) -> None:
    try:
        
        await user_service.delete_user_cache(telegram_user_id=event.sender_id)
            
        text = event.message.message
        message = None
        buttons = None

        admin_list = await user_service.get_admins()            
            
        admin_ids_str = _("").join(
            f"{i}. <code>{admin.telegram_user_id}</code><br>"
            async for i, admin in enumerate(admin_list, 1)
        )

        async with async_translate(user_id=event.sender_id):
            if text == AdminManagment.Texts.VIEW:
                message = _("📋 <b>Admin Users</b>\n\n"
                            "Here is the list of admins:\n\n"
                            "%(admin_ids)s\n"
                            "--------------------------") % {"admin_ids": admin_ids_str}
                buttons = AdminManagment.buttons()

            elif text == AdminManagment.Texts.ADD:
                message = _("➕ <b>Add a New Admin</b>\n\n"
                            "Please enter the Telegram ID of the user 📝")
                buttons = BackToAdminManagment.buttons()
                await user_service.set_user_cache(
                    telegram_user_id=event.sender_id, 
                    step=States.ADD_ADMIN.value
                )

            elif text == AdminManagment.Texts.REMOVE:
                message = _("❌ <b>Remove Admins</b>\n\n"
                            "Please select from the following IDs:\n\n"
                            "%(admin_ids)s\n"
                            "--------------------------") % {"admin_ids": admin_ids_str}
                buttons = BackToAdminManagment.buttons()
                await user_service.set_user_cache(
                    telegram_user_id=event.sender_id, 
                    step=States.REMOVE_ADMIN.value
                )

            await bot.send_message(
                entity=event.chat_id,
                message=message,
                buttons=buttons
            )

    except Exception as e:
        await user_service.delete_user_cache(telegram_user_id=event.sender_id)
        logger.error("Error in admin management.", exc_info=e)
    finally:
        raise events.StopPropagation


async def add_del_admin(event: Message) -> None:
    async with async_translate(user_id=event.sender_id):
        try:
            user_id_str: str = str(event.message.message)
            message: str = "Default Text"
            buttons = None

            if not user_id_str.isdigit():
                message = _("⚠️ Invalid user ID.")
                buttons = BackToAdminManagment.buttons()
            
            else:
                user_id = int(user_id_str)
                existing_user = await user_service.get_user(telegram_user_id=user_id)
                user_cache = await user_service.get_user_cache(telegram_user_id=event.sender_id)

                if not user_cache:
                    message = _("❌ You do not have permission to manage admins.")
                    buttons = AdminManagment.buttons()
                
                else:

                    if user_cache.step == States.ADD_ADMIN:
                        if existing_user:
                            message = _("⚠️ User with ID <b>%(user_id)d</b> already exists.") % {'user_id': user_id}
                            buttons = BackToAdminManagment.buttons()
                        else:
                            added = await user_service.update_user(
                                telegram_user_id=user_id,
                                is_admin=True
                            )
                            if added:
                                message = _("✅ Admin added successfully! User ID: <b>%(user_id)d</b>") % {'user_id': user_id}
                                buttons = AdminManagment.buttons()
                            else:
                                message = _("❌ Failed to add admin. Please try again.")
                                buttons = BackToAdminManagment.buttons()
                    
                    elif user_cache.step == States.REMOVE_ADMIN:
                        if not existing_user:
                            message = _("⚠️ No user found with ID <b>%(user_id)d</b>.") % {'user_id': user_id}
                            buttons = BackToAdminManagment.buttons()
                        else:
                            deleted = await user_service.update_user(
                                telegram_user_id=user_id,
                                is_admin=False
                            )
                            if deleted:
                                message = _("✅ Admin removed successfully! User ID: <b>%(user_id)d</b>") % {'user_id': user_id}
                                buttons = AdminManagment.buttons()
                            else:
                                message = _("❌ Failed to remove admin. Please try again.")
                                buttons = BackToAdminManagment.buttons()
                    
                    else:
                        message = _("⚠️ Unexpected step. Returning to admin panel.")
                        buttons = AdminPanel.buttons()

        except Exception as e:
            message = _(Messages.ERROR_IN_PROCESSING)
            buttons = AdminManagment.buttons()
            logger.error("Error in add or delete admin.", exc_info=e)
        finally:
            
            await bot.send_message(
                entity=event.chat_id,
                message=message,
                buttons=buttons,
            )
            
            raise events.StopPropagation





