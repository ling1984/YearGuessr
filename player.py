import time

def get_active_device(sp):
    """Returns the currently active Spotify device, or None."""
    try:
        devices = sp.devices()
        for device in devices['devices']:
            if device['is_active']:
                return device
        return None
    except Exception as e:
        print(f"Error checking devices: {e}")
        return None

def play_track(sp, uri):
    """
    Plays a track on the active Spotify device.
    Returns True if successful, False otherwise.
    """
    device = get_active_device(sp)
    if not device:
        # Check if there are ANY devices, maybe not active
        try:
            devices = sp.devices()
            if devices['devices']:
                # Try to use the first available device
                device_id = devices['devices'][0]['id']
                print(f"Activating device: {devices['devices'][0]['name']}")
                sp.transfer_playback(device_id=device_id, force_play=False)
                time.sleep(1) # Wait for transfer
            else:
                print("[red]No Spotify devices found.[/red] Please open Spotify on your phone or desktop.")
                return False
        except Exception as e:
             print(f"[red]Error finding devices:[/red] {e}")
             return False
    
    try:
        # Start playback
        # Note: We can only play tracks if we have Premium.
        # But start_playback doc says it works for Premium.
        sp.start_playback(uris=[uri])
        return True
    except Exception as e:
        print(f"[red]Error starting playback:[/red] {e}")
        if "Premium" in str(e):
             print("[yellow]Note: Remote control playback requires Spotify Premium.[/yellow]")
        return False

def stop_playback(sp):
    """Pauses playback."""
    try:
        sp.pause_playback()
    except:
        pass
