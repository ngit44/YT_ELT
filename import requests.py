import requests
import json

import os
from dotenv import load_dotenv

load_dotenv(dotenv_path='./.env')  # Load environment variables from .env file
API_KEY = os.getenv('API_KEY')
CHANNEL_HANDLE = "MrBeast"
maxResult = 50


        
url = f'https://youtube.googleapis.com/youtube/v3/channels?part=contentDetails&forHandle={CHANNEL_HANDLE}&key={API_KEY}'
response = requests.get(url)
data = response.json()
print(json.dumps(data, indent=4))

Channel_id = "UCX6OQ3DkcsbYNE6H8uQQuVA"
Playlist_id = "UUX6OQ3DkcsbYNE6H8uQQuVA"