import spotipy
from spotipy.oauth2 import SpotifyOAuth
import config

def get_spotify_client():
    """
    Returns an authenticated spotipy.Spotify client instance.
    Handles the OAuth2 flow automatically.
    """
    if not config.CLIENT_ID or not config.CLIENT_SECRET:
        raise ValueError("Missing Spotify API credentials. Please set SPOTIPY_CLIENT_ID and SPOTIPY_CLIENT_SECRET in .env file.")

    # Using PKCE flow is safer for CLI apps, but Spotipy's SpotifyOAuth handles standard Authorization Code Flow well.
    # We rely on Spotipy's default behavior which opens the browser for the user to login.
    auth_manager = SpotifyOAuth(
        client_id=config.CLIENT_ID,
        client_secret=config.CLIENT_SECRET,
        redirect_uri=config.REDIRECT_URI,
        scope=config.SCOPE,
        cache_path=".spotify_token.cache",
        open_browser=True
    )
    
    return spotipy.Spotify(auth_manager=auth_manager)
