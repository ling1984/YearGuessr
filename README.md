# YearGuessr

A CLI-based game where you guess the release year of your liked songs on Spotify.

## Features
- **Daily Challenge**: A new year is chosen each day based on your library and the date.
- **Personalized**: Uses your own "Liked Songs".
- **Remote Control**: Plays the snippets directly on your active Spotify device (Desktop/Mobile).
- **Hints**: Tells you if the year is higher or lower.

## Prerequisites
- **Python 3.8+**
- **Spotify Premium** (Required for controlling playback via API).
- A Spotify Developer App (Client ID & Secret).

## Setup

1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Create Spotify App**:
    - Go to [Spotify Developer Dashboard](https://developer.spotify.com/dashboard).
    - Create a new app.
    - Set Redirect URI to `https://github.com/ling1984/YearGuessr`.
    - Note your **Client ID** and **Client Secret**.

3.  **Configure Environment**:
    - Create a `.env`
    - Open `.env` and paste your Client ID and Client Secret.

## How to Play

1.  **Open Spotify** on your computer or phone and start playing any song (then pause it if you like). This ensures the device is active.
2.  **Run the Game**:
    ```bash
    python main.py play
    ```
3.  **First Run**:
    - A browser window will open for you to log in to Spotify.
    - It will then download your "Liked Songs" library (this may take a minute if you have thousands of songs).
    - Future runs will use the cached library.

## Commands
- `python main.py play`: Start the daily game.
- `python main.py play --force-sync`: Force a re-download of your liked songs.
- `python main.py sync`: Just sync the library without playing.

## Troubleshooting
- **"No active Spotify device found"**: Make sure Spotify is open and you recently played a track. The API needs an "active" session.
- **"Premium Required"**: API playback control is a Premium-only feature.
