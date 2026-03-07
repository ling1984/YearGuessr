import click
import time
from rich.console import Console
from rich.panel import Panel
from rich.prompt import IntPrompt, Confirm
from rich import print

import auth
import library
import player
import game_logic

console = Console()

@click.group()
def cli():
    """YearGuessr - Guess the year of your liked songs!"""
    pass

@cli.command()
@click.option('--force-sync', is_flag=True, help="Force re-download of liked songs.")
def play(force_sync):
    """Start today's challenge."""
    console.print(Panel.fit("[bold green]YearGuessr[/bold green] - Daily Challenge", border_style="green"))
    
    try:
        sp = auth.get_spotify_client()
        user = sp.me()
        user_id = user['id']
        console.print(f"Logged in as: [bold cyan]{user['display_name']}[/bold cyan]")
    except Exception as e:
        console.print(f"[red]Authentication failed:[/red] {e}")
        console.print("Please check your .env file and ensure you have authorized the app.")
        return

    # Library
    with console.status("[bold green]Loading library...[/bold green]"):
        tracks = library.get_library(sp, force_update=force_sync)
    
    if not tracks:
        console.print("[red]Could not load library. Please check your connection or try --force-sync[/red]")
        return

    # Challenge
    challenge, error = game_logic.get_daily_challenge(tracks, user_id)
    if error:
        console.print(f"[red]Error generating challenge:[/red] {error}")
        return
    
    target_year = challenge['target_year']
    songs = challenge['songs']
    
    console.print(f"\n[bold yellow]Today's Challenge is Ready![/bold yellow]")
    console.print("I have picked a year from your library. You have 5 guesses.")
    console.print("I will play 5 songs from that year.\n")
    
    if not player.get_active_device(sp):
        console.print("[bold red]WARNING:[/bold red] No active Spotify device found.")
        console.print("Please open Spotify on your phone or desktop and start playing something, then pause it.")
        if not Confirm.ask("Ready to continue?"):
            return

    guesses = 0
    max_guesses = 5
    won = False
    
    for i, song in enumerate(songs):
        console.print(Panel(f"[bold]Round {i+1}/{max_guesses}[/bold]", border_style="blue"))
        
        console.print(f"Playing Song {i+1}...")
        if player.play_track(sp, song['uri']):
            console.print("[italic]Music should be playing...[/italic]")
        else:
            console.print("[red]Could not start playback. Skipping song...[/red]")
        
        # User Guess
        while True:
            # We don't want to show the answer, obviously.
            guess = IntPrompt.ask("Guess the Year")
            
            if guess == target_year:
                console.print(f"[bold green]CORRECT! The year was {target_year}![/bold green]")
                player.stop_playback(sp)
                won = True
                break
            elif guess < target_year:
                console.print("[yellow]Higher![/yellow]")
                break # Next song
            else:
                console.print("[yellow]Lower![/yellow]")
                break # Next song
        
        if won:
            break
            
        player.stop_playback(sp)
        if i < max_guesses - 1:
            console.print("Next song coming up...\n")
            time.sleep(1)

    if won:
        console.print(Panel.fit("[bold green]VICTORY![/bold green]", border_style="green"))
    else:
        console.print(Panel.fit(f"[bold red]GAME OVER[/bold red]\nThe year was: [bold]{target_year}[/bold]", border_style="red"))

    console.print("\n[bold]Songs Played:[/bold]")
    for s in songs:
        console.print(f"- {s['name']} by {s['artist']} ({s['album']})")

@cli.command()
def sync():
    """Manually sync your Spotify library."""
    try:
        sp = auth.get_spotify_client()
        console.print("Syncing library...")
        library.get_library(sp, force_update=True)
        console.print("[green]Library synced successfully![/green]")
    except Exception as e:
        console.print(f"[red]Sync failed:[/red] {e}")

if __name__ == '__main__':
    cli()
