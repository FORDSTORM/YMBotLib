from typing import Any, Optional

from pydantic import BaseModel, PrivateAttr
from typing_extensions import Self


class BotContextController(BaseModel):
    """
    Контроллер контекста бота.

    Этот класс предоставляет функциональность для управления контекстом бота,
    включая привязку экземпляра бота к объекту и доступ к нему.
    """

    _bot: Optional["Bot"] = PrivateAttr()  # Приватный атрибут для хранения экземпляра бота

    def model_post_init(self, __context: Any) -> None:
        """
        Метод, вызываемый после инициализации модели.

        Используется для установки экземпляра бота из контекста.

        :param __context: Контекст, содержащий данные, например, экземпляр бота.
        """
        self._bot = __context.get("bot") if __context else None

    def as_(self, bot: Optional["Bot"]) -> Self:
        """
        Привязать объект к экземпляру бота.

        :param bot: Экземпляр бота.
        :return: self Экземпляр объекта.
        """
        self._bot = bot
        return self

    @property
    def bot(self) -> Optional["Bot"]:
        """
        Получить экземпляр бота.

        :return: Экземпляр бота, если он привязан, иначе None.
        """
        return self._bot
