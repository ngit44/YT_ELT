from airflow import DAG
import pendulum
from datetime import timedelta, datetime
from api.video_stats import get_playlist_id, get_video_ids, extract_video_data, save_to_json


# Define the local timezone
local_tz = pendulum.timezone("America/Toronto")

# Default Args
default_args = {
    "owner": "dataengineers",
    "depends_on_past": False,
    "email_on_failure": False,
    "email_on_retry": False,
    "email": "data@engineers.com",
    # 'retries': 1,
    # 'retry_delay': timedelta(minutes=5),
    "max_active_runs": 1,
    "dagrun_timeout": timedelta(hours=1),
    "start_date": datetime(2025, 1, 1, tzinfo=local_tz),
    # 'end_date': datetime(2030, 12, 31, tzinfo=local_tz),
}

with DAG(
    dag_id="produce_json",
    default_args=default_args,
    description="A DAG to extract YouTube video statistics and save them to a JSON file.",
    schedule_interval="0 14 * * *",  # Adjust the schedule as needed
    catchup=False,
) as dag:
    #Define tasks:
    
    # Task 1: Get Playlist ID
    playlist_id = get_playlist_id()
    
    # Task 2: Get Video IDs from the Playlist
    video_ids = get_video_ids(playlist_id)
    
    # Task 3: Extract Video Data
    extract_data = extract_video_data(video_ids)
    
    # Task 4: Save Video Data to JSON
    save_to_json_task= save_to_json(extract_data)
    
    # Define task dependencies
    playlist_id >> video_ids >> extract_data >> save_to_json_task