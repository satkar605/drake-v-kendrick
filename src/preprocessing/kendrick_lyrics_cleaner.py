"""
Kendrick Lamar Lyrics Cleaner - Preprocess lyrics according to established rules
Implements section-based filtering and tidy text conversion
"""

import pandas as pd
import re
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from pathlib import Path
import sys

# Add project root to path
project_root = Path(__file__).parent.parent.parent
sys.path.append(str(project_root))

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

def clean_kendrick_lyrics(lyrics_text: str) -> str:
    """
    Clean Kendrick's lyrics according to preprocessing rules
    
    Args:
        lyrics_text: Raw lyrics with section headers from Genius
        
    Returns:
        Cleaned lyrics with only Kendrick's content
    """
    if not lyrics_text:
        return ""
    
    lines = lyrics_text.split('\n')
    cleaned_lines = []
    in_kendrick_section = False
    current_section = None
    
    for line in lines:
        line = line.strip()
        
        # Skip empty lines
        if not line:
            continue
        
        # Check if this is a section header
        if line.startswith('[') and line.endswith(']'):
            current_section = line
            
            # Rule 1: Skip intros, outros, interludes, and "part" sections
            skip_sections = ['intro', 'outro', 'interlude', 'skit', 'part']
            if any(skip in line.lower() for skip in skip_sections):
                in_kendrick_section = False
                continue
            
            # Rule 2 & 3: Handle Kendrick sections and featured artists
            if 'kendrick' in line.lower():
                # Check if it's a collaboration (Kendrick + other artist)
                if any(feat in line.lower() for feat in ['ft', 'feat', 'featuring', 'with']):
                    # Keep collaborations where Kendrick is mentioned
                    in_kendrick_section = True
                else:
                    # Pure Kendrick section
                    in_kendrick_section = True
            elif any(artist in line.lower() for artist in ['verse', 'chorus', 'hook', 'bridge']):
                # Rule 2: Sections without artist names (assumed to be Kendrick)
                # Only if no other artist is mentioned
                if not any(feat in line.lower() for feat in ['ft', 'feat', 'featuring', 'with']):
                    in_kendrick_section = True
                else:
                    in_kendrick_section = False
            else:
                # Other artist sections - skip
                in_kendrick_section = False
        else:
            # Regular lyric line
            if in_kendrick_section and line:
                cleaned_lines.append(line)
    
    return '\n'.join(cleaned_lines)

def convert_to_tidy_text(lyrics_text: str, song_info: dict) -> pd.DataFrame:
    """
    Convert cleaned lyrics to tidy text format
    
    Args:
        lyrics_text: Cleaned lyrics text
        song_info: Dictionary with song metadata
        
    Returns:
        DataFrame in tidy text format (one word per row)
    """
    if not lyrics_text:
        return pd.DataFrame()
    
    try:
        # Tokenize the text using simple word splitting as fallback
        tokens = word_tokenize(lyrics_text.lower())
    except:
        # Fallback to simple word splitting if NLTK fails
        tokens = lyrics_text.lower().split()
    
    # Create tidy format
    tidy_data = []
    for i, token in enumerate(tokens):
        # Clean token (remove punctuation, etc.)
        clean_token = re.sub(r'[^\w]', '', token)
        
        if clean_token:  # Skip empty tokens
            tidy_row = {
                'song_no': song_info.get('song_no', ''),
                'album_title': song_info.get('album_title', ''),
                'song_title': song_info.get('song_title', ''),
                'word_position': i + 1,
                'word': clean_token,
                'word_lower': clean_token.lower(),
                'song_id': song_info.get('song_id', ''),
                'genius_url': song_info.get('genius_url', '')
            }
            tidy_data.append(tidy_row)
    
    return pd.DataFrame(tidy_data)

def preprocess_kendrick_dataset(input_file: str, output_dir: str = "data/processed"):
    """
    Preprocess Kendrick's entire dataset
    
    Args:
        input_file: Path to raw Kendrick lyrics CSV
        output_dir: Directory to save processed data
    """
    # Create output directory
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    print("Preprocessing Kendrick Lamar's lyrics dataset...")
    print("=" * 60)
    
    # Load raw data
    df = pd.read_csv(input_file)
    print(f"Loaded {len(df)} songs from raw dataset")
    
    # Process each song
    cleaned_songs = []
    tidy_data = []
    
    for idx, row in df.iterrows():
        print(f"\nProcessing: {row['song_title']} ({row['album_title']})")
        
        # Clean lyrics
        cleaned_lyrics = clean_kendrick_lyrics(row['lyrics_raw'])
        
        # Create song info for tidy conversion
        song_info = {
            'song_no': row['song_no'],
            'album_title': row['album_title'],
            'song_title': row['song_title'],
            'song_id': row['song_id'],
            'genius_url': row['genius_url']
        }
        
        # Convert to tidy format
        song_tidy = convert_to_tidy_text(cleaned_lyrics, song_info)
        
        if not song_tidy.empty:
            tidy_data.append(song_tidy)
            
            # Store cleaned song data
            cleaned_song = {
                'song_no': row['song_no'],
                'album_title': row['album_title'],
                'song_title': row['song_title'],
                'lyrics_raw': row['lyrics_raw'],
                'lyrics_cleaned': cleaned_lyrics,
                'word_count': len(song_tidy),
                'song_id': row['song_id'],
                'genius_url': row['genius_url']
            }
            cleaned_songs.append(cleaned_song)
            
            print(f"  Cleaned lyrics: {len(cleaned_lyrics)} characters")
            print(f"  Words: {len(song_tidy)}")
        else:
            print(f"  No content after cleaning")
    
    # Create DataFrames
    cleaned_df = pd.DataFrame(cleaned_songs)
    tidy_df = pd.concat(tidy_data, ignore_index=True) if tidy_data else pd.DataFrame()
    
    # Save processed data
    cleaned_output = output_path / "kendrick_lyrics_cleaned.csv"
    tidy_output = output_path / "kendrick_lyrics_tidy.csv"
    
    cleaned_df.to_csv(cleaned_output, index=False)
    if not tidy_df.empty:
        tidy_df.to_csv(tidy_output, index=False)
    
    # Print summary
    print(f"\n" + "=" * 60)
    print(f"Preprocessing Summary:")
    print(f"Original songs: {len(df)}")
    print(f"Cleaned songs: {len(cleaned_df)}")
    print(f"Total words: {len(tidy_df)}")
    print(f"Unique words: {tidy_df['word'].nunique() if not tidy_df.empty else 0}")
    print(f"Albums covered: {cleaned_df['album_title'].nunique()}")
    
    print(f"\nFiles saved:")
    print(f"  Cleaned lyrics: {cleaned_output}")
    print(f"  Tidy text: {tidy_output}")
    
    return cleaned_df, tidy_df

if __name__ == "__main__":
    # Preprocess Kendrick's dataset
    input_file = "data/raw/kendrick_lyrics_with_headers.csv"
    cleaned_df, tidy_df = preprocess_kendrick_dataset(input_file) 