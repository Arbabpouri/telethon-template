from enum import IntEnum, auto


class States(IntEnum):
    ADD_ADMIN = 0
    REMOVE_ADMIN = auto()
    ADD_CHANNEL = auto()
    REMOVE_CHANNEL = auto()
    SEARCH_USER = auto()
    BAN_USER = auto()
    UNBAN_USER = auto()
    INCREASE_USER_BALANCE_GET_USER = auto()
    INCREASE_USER_BALANCE_GET_AMOUNT = auto()
    DECREASE_USER_BALANCE_GET_USER = auto()
    DECREASE_USER_BALANCE_GET_AMOUNT = auto()
    GIVE_BALANCE_TO_ALL = auto()
    TAKE_BALANCE_FROM_ALL = auto()
    
