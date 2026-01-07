from feast import FileSource

# Offline data source
user_activity_source = FileSource(
    path="data/user_activity.parquet",  # local file hoặc S3/Azure path
    event_timestamp_column="event_timestamp",
    created_timestamp_column="created_timestamp",
)
