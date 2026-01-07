from feast import FeatureView, Field
from feast.types import Int64, String
from datetime import timedelta
from entities import user
from data_sources import user_activity_source

# Feature view user activity
user_activity_fv = FeatureView(
    name="user_activity_features",
    entities=["user_id"],
    ttl=timedelta(days=1),
    schema=[
        Field(name="total_actions", dtype=Int64),
        Field(name="last_action_type", dtype=String),
    ],
    source=user_activity_source,
    online=True,
)
