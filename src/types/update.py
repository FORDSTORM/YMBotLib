from .base import YandexMessengerObject
from .sender import Sender
from .chat import Chat
from .file import File
from .image import Image

from types import Optional, List
from typing_extensions import Annotated


class Update(YandexMessengerObject):
    # Отправитель сообщения
    from_to: Annotated[Sender, Field(..., alias='from')]

    # Чат, в который было отправлено сообщение
    chat: Chat

    # Текст сообщения
    text: Optional[str]

    # 
    timestamp: int
    message_id: int
    update_id: int
    file: Optional[File]
    images: Optional[List[Image]]
