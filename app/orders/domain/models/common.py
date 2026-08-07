from datetime import datetime
import uuid
from app.orders.domain.models.user import User


class AbstractModel:
    def __init__(
        self,
        id: uuid.UUID | None = None,
        created_at: datetime | None = None,
        updated_at: datetime | None = None,
        created_by: User | None = None,
        updated_by: User | None = None,
    ) -> None:
        self.id = id if id is not None else uuid.uuid4()
        self.created_at = created_at if created_at is not None else datetime.now()
        self.updated_at = updated_at
        self.created_by = created_by
        self.updated_by = updated_by
