import json
import os
from rich.progress import Progress
import config

def parse_release_year(release_date):
    """Parses the year from a release date string (YYYY-MM-DD or YYYY)."""
    if not release_date:
        return None
    try:
        return int(release_date.split("-")[0])
    except ValueError:
        return None

def fetch_all_liked_songs(sp):
    """
    Fetches all liked songs from the user's library.
    Handles pagination and displays a progress bar.
    """
    tracks = []
    offset = 0
    limit = 50
    
    # First call to get total count
    try:
        results = sp.current_user_saved_tracks(limit=1, offset=0)
        total = results['total']
    except Exception as e:
        print(f"Error connecting to Spotify: {e}")
        return []

    # New line because there was a bug with Fetching/Found in same line
    print(f"Found {total} liked songs.\n")

    with Progress() as progress:
        task = progress.add_task("[green]Fetching library...", total=total)
        
        while offset < total:
            try:
                results = sp.current_user_saved_tracks(limit=limit, offset=offset)
                items = results['items']
                
                if not items:
                    break
                
                for item in items:
                    track = item.get('track')
                    if not track:
                        continue

                    # Handle local files or unavailable tracks
                    if track.get('is_local'):
                        continue

                    release_date = track['album'].get('release_date')
                    year = parse_release_year(release_date)
                    
                    if year: # Only keep songs with valid years
                        tracks.append({
                            'uri': track['uri'],
                            'name': track['name'],
                            'artist': ", ".join([a['name'] for a in track['artists']]),
                            'year': year,
                            'album': track['album']['name']
                        })
                
                offset += len(items)
                progress.update(task, advance=len(items))
                
            except Exception as e:
                print(f"Error fetching batch at offset {offset}: {e}")
                break
                
    return tracks

def save_cache(tracks):
    """Saves the track list to a local JSON file."""
    try:
        with open(config.CACHE_FILE, 'w', encoding='utf-8') as f:
            json.dump(tracks, f, ensure_ascii=False, indent=2)
        print(f"Saved {len(tracks)} tracks to cache.")
    except Exception as e:
        print(f"Error saving cache: {e}")

def load_cache():
    """Loads the track list from the local JSON file."""
    if not os.path.exists(config.CACHE_FILE):
        return None
    try:
        with open(config.CACHE_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"Error loading cache: {e}")
        return None

def get_library(sp, force_update=False):
    """
    Returns the list of liked songs. 
    Uses cache if available, otherwise fetches from API.
    """
    if not force_update:
        cache = load_cache()
        if cache:
            return cache
    
    print("Local cache missing or update requested.")
    tracks = fetch_all_liked_songs(sp)
    if tracks:
        save_cache(tracks)
    return tracks
