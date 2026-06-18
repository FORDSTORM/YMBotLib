from .base import YandexMessengerObject
from typing import Optional, Dict, Any


class Button(YandexMessengerObject):
    """
    Модель кнопки.
    Используется в запросах для описания инлайн-кнопки под текстовым сообщением.
    """
    text: str
    """Текст на инлайн-кнопке"""
    callback_data: Optional[Dict[str, Any]]
    """*Необязательно*. Данные, которые будут отправлены на сервер при нажатии кнопки"""
