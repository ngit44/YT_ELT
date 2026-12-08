import requests
import json

import os
from dotenv import load_dotenv

load_dotenv(dotenv_path='./.env')  # Load environment variables from .env file
API_KEY = os.getenv('API_KEY')


def get_playlist_id():
    try:
        
        url = f'https://youtube.googleapis.com/youtube/v3/channels?part=contentDetails&forHandle=MrBeast&key={API_KEY}'

        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for HTTP errors
        #print(response)
        data = response.json()
        channel_items = data['items'][0]
        channel_playlistId = channel_items['contentDetails']['relatedPlaylists']['uploads']

        #data=response.json()
        #print(channel_playlistId)
        # print(json.dumps(data, indent=4))
        return channel_playlistId
    except requests.exceptions.RequestException as e:
        raise e
    
# To execute this function:
if __name__ == "__main__":
    try:
        playlist_id = get_playlist_id()
        print(f"Playlist ID: {playlist_id}")
    except Exception as e:
        print(f"An error occurred: {e}")