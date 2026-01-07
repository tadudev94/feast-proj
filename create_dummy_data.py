# create_dummy_data.py
import pandas as pd
from datetime import datetime

# Dummy data
data = {
    "user_id": [1, 2, 3],
    "event_timestamp": [datetime.now(), datetime.now(), datetime.now()],
    "created_timestamp": [datetime.now(), datetime.now(), datetime.now()],
    "total_actions": [5, 3, 8],
    "last_action_type": ["click", "view", "purchase"]
}

df = pd.DataFrame(data)

# Ghi ra file parquet
df.to_parquet("data/user_activity.parquet")
print("Dummy data file created: feast_project/data/user_activity.parquet")
