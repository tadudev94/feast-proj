from feast import Entity
from feast.types import Int64

# Entity User
user = Entity(
    name="user_id",
    description="Người dùng của app",
    value_type=Int64,
)
