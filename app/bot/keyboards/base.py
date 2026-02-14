import abc
from typing import Optional, List, Dict, Any, Tuple, final
from telethon import Button


_CALLBACK_SEP = "|"
_CALLBACK_KV_SEP = ":"


class _KeyboardBase(abc.ABC):

    @classmethod
    @abc.abstractmethod
    def buttons(cls, *args, **kwargs) -> List[List[Button]]:
        raise NotImplementedError


class KeyboardTextBase(_KeyboardBase, abc.ABC):
    
    @final
    @staticmethod
    def text(text: str, resize: Optional[bool] = True, single_use: Optional[bool] = True):
        return Button.text(text, resize=resize, single_use=single_use)
    
    def __init_subclass__(cls):
        super().__init_subclass__()
        
        if cls.Texts is KeyboardTextBase.Texts:
            raise TypeError(
                f"{cls.__name__} must define its own Texts class."
            )
 
    class Texts:
        pass


class KeyboardCallbackBase(_KeyboardBase, abc.ABC):
    
    prefix: str = None

    @final
    @classmethod
    def inline(cls, text: str, action: str, **kwargs):

        if not cls.prefix:
            raise ValueError(
                f"{cls.__name__} must define 'prefix' to use inline buttons."
            )

        parts = [cls.prefix, action]

        for k, v in kwargs.items():
            parts.append(f"{k}{_CALLBACK_KV_SEP}{v}")

        data = _CALLBACK_SEP.join(parts).encode()

        return Button.inline(text, data=data)

    @final
    @classmethod
    def parse_data(cls, data: bytes) -> Tuple[str, Dict[str, Any]] | None:
        
        
        
        if not cls.prefix:
            return None

        raw = data.decode()
        parts = raw.split(_CALLBACK_SEP)
        
        if len(parts) < 2:
            return None

        if parts[0] != cls.prefix:
            return None

        action = parts[1]
        payload = {}
        

        for item in parts[2:]:
            k, v = item.split(_CALLBACK_KV_SEP)
            payload[k] = v

        return action, payload
    
    def __init_subclass__(cls):
        super().__init_subclass__()
        
        if not cls.prefix:
            raise TypeError(
                f"{cls.__name__} must define 'prefix'."
            )

        if cls.Actions is KeyboardCallbackBase.Actions:
            raise TypeError(
                f"{cls.__name__} must define Actions class."
            )

    class Actions:
        pass
    
