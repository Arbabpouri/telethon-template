from pydantic import BaseModel


class UserSchema(BaseModel):
    id: int
    user_id: int
    balance: int
    is_admin: bool
    is_banned: bool
    