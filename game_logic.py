import random
import datetime

def get_daily_challenge(tracks, user_id):
    """
    Selects a daily year and 5 songs based on the user's library and today's date.
    
    Args:
        tracks (list): List of track dicts from library.py
        user_id (str): Spotify User ID.
        
    Returns:
        tuple: ({'target_year': int, 'songs': list}, error_message)
    """
    if not tracks:
        return None, "No tracks found in library."
        
    # Filter tracks by year
    years = {}
    for track in tracks:
        y = track['year']
        if y not in years:
            years[y] = []
        years[y].append(track)
    
    # Filter years with < 5 songs
    valid_years = [y for y, t in years.items() if len(t) >= 5]
    
    if not valid_years:
        return None, "Not enough songs in library to play (need at least one year with 5+ songs)."
    
    # Seed based on User ID and Date
    # This ensures the same challenge for the same user on the same day
    date_str = datetime.date.today().isoformat()
    seed_str = f"{user_id}_{date_str}"
    
    # We use a separate Random instance to not affect global random state
    rng = random.Random(seed_str)
    
    target_year = rng.choice(valid_years)
    potential_songs = years[target_year]
    
    # Ensure songs are unique (by URI)
    unique_songs = {s['uri']: s for s in potential_songs}.values()
    if len(unique_songs) < 5:
         # Should not happen due to valid_years check, but safe guard
         return None, f"Year {target_year} has duplicate songs causing < 5 unique tracks."
         
    selected_songs = rng.sample(list(unique_songs), 5)
    
    return {
        "target_year": target_year,
        "songs": selected_songs
    }, None
