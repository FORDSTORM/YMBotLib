from .base import YandexMessengerObject
from typing import Optional


class Sender(YandexMessengerObject):
    login: str
    """
    Логин пользователя, который отправил сообщение
    *Ограничение*. Указывается для сообщений из чатов
    """
    id: str
    """
    id канала, администратор которого отправил сообщение
    *Ограничение*. Указывается для сообщений в каналах
    """
    display_name: Optional[str]
    """Отображаемое имя отправителя"""
    robot: Optional[bool]
    """Признак, является ли отправитель ботом"""
