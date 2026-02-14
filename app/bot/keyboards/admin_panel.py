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
            [cls.text(cls.Texts.BOT_STATS, resize=True)],
            [
                cls.text(cls.Texts.ADMIN_MANAGEMENT, resize=True),
                cls.text(cls.Texts.USER_MANAGEMENT, resize=True),
            ],
            [cls.text(cls.Texts.CHANNEL_MANAGEMENT, resize=True)],
            [cls.text(cls.Texts.BROADCAST, resize=True)],
            [cls.text(cls.Texts.SETTINGS, resize=True)],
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
            [cls.text(cls.Texts.VIEW, resize=True)],
            [
                cls.text(cls.Texts.ADD, resize=True),
                cls.text(cls.Texts.REMOVE, resize=True),
            ],
            [cls.text(cls.Texts.BACK, resize=True)],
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
            [cls.text(cls.Texts.SEARCH, resize=True)],
            [
                cls.text(cls.Texts.BAN, resize=True),
                cls.text(cls.Texts.UNBAN, resize=True),
            ],
            [cls.text(cls.Texts.BACK, resize=True)],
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
                cls.text(cls.Texts.SEND_TO_USER, resize=True),
                cls.text(cls.Texts.SEND_TO_USERS, resize=True),
            ],
            [
                cls.text(cls.Texts.FORWARD_TO_USER, resize=True),
                cls.text(cls.Texts.FORWARD_TO_USERS, resize=True),
            ],
            [
                cls.text(cls.Texts.BACK, resize=True),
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
    


