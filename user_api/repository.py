import uuid

from user_api.models import User


class UserNotFoundError(Exception):
    pass


class DuplicateEmailError(Exception):
    pass


class InMemoryUserRepository:
    def __init__(self) -> None:
        self._users: dict[str, User] = {}
        self._email_index: dict[str, str] = {}

    def create(self, name: str, email: str) -> User:
        key = email.lower()
        if key in self._email_index:
            raise DuplicateEmailError(email)
        user = User(id=str(uuid.uuid4()), name=name.strip(), email=email)
        self._users[user.id] = user
        self._email_index[key] = user.id
        return user

    def list(self) -> list[User]:
        return list(self._users.values())

    def get(self, user_id: str) -> User | None:
        return self._users.get(user_id)

    def update(self, user_id: str, name: str | None, email: str | None) -> User:
        user = self._users.get(user_id)
        if user is None:
            raise UserNotFoundError(user_id)
        if email is not None:
            key = email.lower()
            existing = self._email_index.get(key)
            if existing is not None and existing != user_id:
                raise DuplicateEmailError(email)
            self._email_index.pop(user.email.lower(), None)
            self._email_index[key] = user_id
            user.email = email
        if name is not None:
            user.name = name.strip()
        return user

    def delete(self, user_id: str) -> None:
        user = self._users.pop(user_id, None)
        if user is None:
            raise UserNotFoundError(user_id)
        self._email_index.pop(user.email.lower(), None)