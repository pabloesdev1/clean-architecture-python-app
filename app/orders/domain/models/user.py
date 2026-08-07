import uuid

class User():
    def __init__(
        self,
        id: uuid.UUID,
        name: str,
        email: str,
        password_hash: str,
        **kwargs,
    ) -> None:
        super().__init__(**kwargs)
        self.id = id
        self.name = name
        self.email = email
        self.password_hash = password_hash
