from dataclasses import dataclass

@dataclass
class User:
    id: int
    username: str
    name: str
    chatId: int
    userId: int