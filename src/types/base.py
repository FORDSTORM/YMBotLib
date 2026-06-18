from pydantic import BaseModel, Field
from typing import Optional, Dict, Any
from ..client.context_controller import BotContextController


class YandexMessengerObject(BotContextController, BaseModel):
    """
    Базовый класс для объектов API.
    """

    class Config:
        extra = "forbid"
