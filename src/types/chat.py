from types.base import YandexMessengerObject
from types.user import User
from chat_type import ChatType
from typing import Optional


class Chat(YandexMessengerObject):
    type: ChatType
    """
    Тип чата
    *Ограничения*.
        Возможные значения:
            * private — приватный чат;
            * group — групповой чат;
            * channel — канал.
    """
    id: Optional[str]
    """
    Идентификатор чата
    *Ограничения*.
        У чата с типом private нет значимого идентификатора. В таком чате всегда два участника — бот и его собеседник. 
        Собеседника нужно определять по объекту типа User, который обычно расположен рядом.
    """
    user: Optional[User]
