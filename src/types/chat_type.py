from enum import Enum


class ChatType(Enum):
    PRIVATE_CHAT = "private"
    GROUP_CHAT = "group"
    CHANNEL = "channel"
