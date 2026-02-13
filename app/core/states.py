from enum import IntEnum, auto


class States(IntEnum):
    ADD_ADMIN = 0
    REMOVE_ADMIN = auto()
    ADD_CHANNEL = auto()
    REMOVE_CHANNEL = auto()
    INCREASE_USER_BALANCE_GET_USER = auto()
    INCREASE_USER_BALANCE_GET_AMOUNT = auto()
    
    
