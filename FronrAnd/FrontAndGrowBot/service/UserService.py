from FronrAnd.FrontAndGrowBot import UserRepository
from FronrAnd.FrontAndGrowBot.model import User

class UserService:
    def __init__(self, repo: UserRepository):
        self.repo = repo


    def get_user_by_id(self, user_id: int) -> User | None:
        return self.repo.find_by_id(user_id)

    def create_user(self, name: str, email: str) -> User:
        user = User(id=self.repo.get_next_id(), name=name, email=email)
        self.repo.save(user)
        return user