from .base import YandexMessengerObject


class File(YandexMessengerObject):
    """
    Модель файла.
    Используется в ответах для описания файла.
    """

    id: str
    """Идентификатор файла для загрузки через API"""
    name: str
    """Имя файла"""
    size: int
    """Размер файла в байтах"""
