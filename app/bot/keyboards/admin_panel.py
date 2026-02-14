from typing import List
from telethon import Button
from app.core.i18n import _
from app.bot.keyboards.base import KeyboardTextBase, KeyboardCallbackBase
from app.constants.text_common import ButtonsTexts


class AdminPanel(KeyboardTextBase):
    
    class Texts:
        BOT_STATS = _("📊 Bot Statistics")
        ADMIN_MANAGEMENT = _("🛡 Admin Management")
        USER_MANAGEMENT = _("👥 User Management")
        CHANNEL_MANAGEMENT = _("📢 Channel Management")
        BROADCAST_MESSAGE_PANEL = _("✉️ Broadcast Message")
        SETTINGS = _("⚙️ Bot Settings")
    
    @classmethod
    def buttons(cls) -> List[List[Button]]:
        return [
            [cls.text(cls.Texts.BOT_STATS)],
            [
                cls.text(cls.Texts.ADMIN_MANAGEMENT),
                cls.text(cls.Texts.USER_MANAGEMENT),
            ],
            [cls.text(cls.Texts.CHANNEL_MANAGEMENT)],
            [cls.text(cls.Texts.BROADCAST)],
            [cls.text(cls.Texts.SETTINGS)],
        ]


class AdminManagment(KeyboardTextBase):
    
    class Texts:
        VIEW = _("👤 View Admins")
        ADD = _("➕ Add Admin")
        REMOVE = _("➖ Remove Admin")
        BACK = ButtonsTexts.BACK_TO_ADMIN_PANEL
    
    @classmethod
    def buttons(cls) -> List[List[Button]]:
        return [
            [cls.text(cls.Texts.VIEW)],
            [
                cls.text(cls.Texts.ADD),
                cls.text(cls.Texts.REMOVE),
            ],
            [cls.text(cls.Texts.BACK)],
        ]
        

class UserManagment(KeyboardTextBase):
    
    class Texts:
        SEARCH = _("🔎 Search User")
        BAN = _("🚫 Ban User")
        UNBAN = _("✅ Unban User")
        BACK = ButtonsTexts.BACK_TO_ADMIN_PANEL

    @classmethod
    def buttons(cls) -> List[List[Button]]:
        return [
            [cls.text(cls.Texts.SEARCH)],
            [
                cls.text(cls.Texts.BAN),
                cls.text(cls.Texts.UNBAN),
            ],
            [cls.text(cls.Texts.BACK)],
        ]


class BroadcastMessagePanel(KeyboardTextBase):
    
    class Texts:
        SEND_TO_USER = _("")
        SEND_TO_USERS = _("")
        FORWARD_TO_USER = _("")
        FORWARD_TO_USERS = _("")
        BACK = ButtonsTexts.BACK_TO_ADMIN_PANEL
    
    @classmethod
    def buttons(cls) -> List[List[Button]]:
        return [
            [
                cls.text(cls.Texts.SEND_TO_USER),
                cls.text(cls.Texts.SEND_TO_USERS),
            ],
            [
                cls.text(cls.Texts.FORWARD_TO_USER),
                cls.text(cls.Texts.FORWARD_TO_USERS),
            ],
            [
                cls.text(cls.Texts.BACK),
            ]
        ]


class ChannelManagment(KeyboardCallbackBase):
    
    prefix: str = "ch"
    
    class Actions:
        ADD = "add"
        REMOVE = "remove"
    
    @classmethod
    def buttons(cls, channel_ids: list[int]):
        buttons = []
        
        
         
        return buttons


class BackToAdminManagment(KeyboardTextBase):
    
    class Texts:
        BACK_TO_ADMIN_MANAGMENT = _("🔙 Back to Admin Management")
    
    @classmethod
    def buttons(cls) -> List[List[Button]]:
        return [
            [
                cls.text(text=cls.Texts.BACK_TO_ADMIN_MANAGMENT),
            ]
        ]



