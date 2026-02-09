from pydantic import BaseModel


class UserModelSchema(BaseModel):
    id: int
    user_id: int
    balance: int
    is_admin: bool
    is_banned: bool

    class Meta:
        orm_mode = True
