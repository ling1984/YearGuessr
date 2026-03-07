import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Spotify API Credentials
CLIENT_ID = os.getenv("SPOTIPY_CLIENT_ID")
CLIENT_SECRET = os.getenv("SPOTIPY_CLIENT_SECRET")
REDIRECT_URI = os.getenv("SPOTIPY_REDIRECT_URI", "http://localhost:8888/callback")

# Scopes required for the application
# user-library-read: To fetch liked songs
# user-modify-playback-state: To play/pause music
# user-read-playback-state: To check active device
SCOPE = "user-library-read user-modify-playback-state user-read-playback-state"

# Local cache file for the library
CACHE_FILE = "library_cache.json"
