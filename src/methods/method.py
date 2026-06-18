from typing import Type, Optional, Dict, Any


class BaseMethod:
    """
    Базовый класс для методов API.
    """
    def __init__(self, client: AsyncApiClient, endpoint: str, method: str = "POST"):
        self.client = client
        self.endpoint = endpoint
        self.method = method

    async def execute(self, **kwargs) -> Dict[str, Any]:
        """
        Выполняет запрос к API.
        """
        return await self.client._make_request(self.method, self.endpoint, kwargs)