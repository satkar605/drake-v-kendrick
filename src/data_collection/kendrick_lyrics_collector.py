"""
Kendrick Lamar Lyrics Collector - Explore data structure and collect lyrics
"""

import os
import pandas as pd
from dotenv import load_dotenv
import lyricsgenius as lg
import time
import requests

# Load environment variables
load_dotenv()

# Kendrick Lamar albums to collect
KENDRICK_ALBUMS = [
    "Section.80",
    "good kid, m.A.A.d city",
    "To Pimp a Butterfly",
    "DAMN.",
    "Mr. Morale & the Big Steppers",
    "GNX"
]

def collect_kendrick_lyrics():
    """Collect Kendrick's lyrics with section headers intact for precise filtering"""
    
    # Initialize Genius API with longer timeout
    access_token = os.getenv('GENIUS_ACCESS_TOKEN')
    genius = lg.Genius(access_token)
    genius.verbose = False
    genius.remove_section_headers = False  # Keep headers for precise filtering
    
    # Increase timeout for requests - use the correct attribute
    genius._session.timeout = 30  # 30 seconds instead of 5
    
    all_songs = []
    song_number = 1
    
    print("Starting Kendrick Lamar lyrics collection with section headers...")
    print("=" * 60)
    
    for album_name in KENDRICK_ALBUMS:
        print(f"\nProcessing album: {album_name}")
        print("-" * 40)
        
        max_retries = 3
        retry_count = 0
        
        while retry_count < max_retries:
            try:
                # Search for the album
                album = genius.search_album(album_name, "Kendrick Lamar")
                
                if album:
                    print(f"Found album: {album.name}")
                    print(f"Album URL: {album.url}")
                    print(f"Number of tracks: {len(album.tracks)}")
                    
                    # Get all tracks from the album
                    for track in album.tracks:
                        song_title = track.song.title
                        print(f"\n  Processing track: {song_title}")
                        
                        track_retry_count = 0
                        track_max_retries = 3
                        
                        while track_retry_count < track_max_retries:
                            try:
                                # Get detailed song info with lyrics
                                song = genius.search_song(song_title, "Kendrick Lamar")
                                
                                if song and song.lyrics:
                                    # Keep raw lyrics with section headers for manual filtering
                                    song_data = {
                                        'song_no': song_number,
                                        'album_title': album.name,
                                        'song_title': song.title,
                                        'lyrics_raw': song.lyrics,  # Raw lyrics with section headers
                                        'genius_url': song.url,
                                        'release_date': getattr(song, 'release_date', 'Unknown'),
                                        'album_id': getattr(album, 'id', 'Unknown'),
                                        'song_id': getattr(song, 'id', 'Unknown')
                                    }
                                    
                                    # Print sample of available attributes
                                    print(f"    Song ID: {song_data['song_id']}")
                                    print(f"    Raw lyrics length: {len(song.lyrics)} characters")
                                    print(f"    First 100 chars: {song.lyrics[:100]}...")
                                    
                                    # Show section headers found
                                    lines = song.lyrics.split('\n')
                                    section_headers = [line for line in lines if line.strip().startswith('[') and line.strip().endswith(']')]
                                    print(f"    Section headers found: {len(section_headers)}")
                                    for header in section_headers[:5]:  # Show first 5 headers
                                        print(f"      - {header}")
                                    
                                    all_songs.append(song_data)
                                    song_number += 1
                                    break  # Success, exit retry loop
                                    
                                else:
                                    print(f"    Could not retrieve lyrics for {song_title}")
                                    break
                                    
                            except (requests.exceptions.Timeout, requests.exceptions.ConnectionError) as e:
                                track_retry_count += 1
                                print(f"    Timeout/Connection error for {song_title} (attempt {track_retry_count}/{track_max_retries}): {e}")
                                if track_retry_count < track_max_retries:
                                    time.sleep(5)  # Wait 5 seconds before retry
                                else:
                                    print(f"    Failed to get lyrics for {song_title} after {track_max_retries} attempts")
                            except Exception as e:
                                print(f"    Error processing track {song_title}: {e}")
                                break
                        
                        # Add delay between tracks to avoid rate limiting
                        time.sleep(2)
                        
                    break  # Success, exit album retry loop
                    
                else:
                    print(f"Could not find album: {album_name}")
                    break
                    
            except (requests.exceptions.Timeout, requests.exceptions.ConnectionError) as e:
                retry_count += 1
                print(f"Timeout/Connection error for album {album_name} (attempt {retry_count}/{max_retries}): {e}")
                if retry_count < max_retries:
                    print(f"Waiting 10 seconds before retry...")
                    time.sleep(10)
                else:
                    print(f"Failed to process album {album_name} after {max_retries} attempts")
            except Exception as e:
                print(f"Error processing album {album_name}: {e}")
                break
        
        # Add delay between albums to avoid rate limiting
        time.sleep(3)
    
    # Create DataFrame
    if all_songs:
        df = pd.DataFrame(all_songs)
        
        print(f"\n" + "=" * 60)
        print(f"Collection Summary:")
        print(f"Total songs collected: {len(df)}")
        print(f"Albums covered: {df['album_title'].nunique()}")
        print(f"Total raw lyrics characters: {df['lyrics_raw'].str.len().sum()}")
        
        # Show DataFrame structure
        print(f"\nDataFrame Structure:")
        print(f"Columns: {list(df.columns)}")
        print(f"Shape: {df.shape}")
        
        # Show sample data
        print(f"\nSample data (first 3 rows):")
        print(df[['song_no', 'album_title', 'song_title']].head(3))
        
        # Save to CSV
        output_file = "data/raw/kendrick_lyrics_with_headers.csv"
        df.to_csv(output_file, index=False)
        print(f"\nData saved to: {output_file}")
        
        return df
    else:
        print("No songs were collected!")
        return None

if __name__ == "__main__":
    df = collect_kendrick_lyrics() 