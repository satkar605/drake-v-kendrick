"""
Section-Based Lyrics Filter - Extract only main artist verses based on section headers
"""

import re
from typing import List, Tuple

def extract_artist_sections(lyrics_text: str, main_artist: str) -> Tuple[str, dict]:
    """
    Extract only main artist's sections based on section headers
    
    Args:
        lyrics_text: Raw lyrics with section headers from Genius
        main_artist: Main artist name to keep (e.g., "Drake", "Kendrick Lamar")
        
    Returns:
        Tuple of (artist_lyrics, extraction_stats)
    """
    if not lyrics_text:
        return "", {"total_sections": 0, "artist_sections": 0, "other_sections": 0}
    
    lines = lyrics_text.split('\n')
    artist_lines = []
    current_section = None
    in_artist_section = False
    
    extraction_stats = {
        "total_sections": 0,
        "artist_sections": 0,
        "other_sections": 0,
        "sections_found": []
    }
    
    for line in lines:
        line = line.strip()
        
        # Check if this is a section header
        if line.startswith('[') and line.endswith(']'):
            extraction_stats["total_sections"] += 1
            current_section = line
            
            # Check if it's main artist's section
            if main_artist in line and not any(feat in line.lower() for feat in ['ft', 'feat', 'featuring']):
                in_artist_section = True
                extraction_stats["artist_sections"] += 1
                extraction_stats["sections_found"].append(f"{main_artist}: {line}")
            else:
                in_artist_section = False
                extraction_stats["other_sections"] += 1
                extraction_stats["sections_found"].append(f"Other: {line}")
        else:
            # Regular lyric line
            if in_artist_section and line:
                artist_lines.append(line)
    
    artist_lyrics = '\n'.join(artist_lines)
    
    return artist_lyrics, extraction_stats

def test_section_filtering():
    """Test the section-based filtering with sample lyrics"""
    
    # Sample lyrics with section headers (like Genius provides)
    sample_lyrics = """
[Intro: Drake]
Yeah, yeah
Money just changed everything

[Verse 1: Drake]
I wonder how life without it would go
From the concrete who knew that a flower would grow
Looking down from the top and it's crowded below
My fifteen minutes started an hour ago

[Chorus: Alicia Keys]
All I see is fireworks
Every night it's fireworks
All I see is fireworks
Taking off like fireworks

[Verse 2: Drake]
I'm just such a gentleman, you should give it up for me
Look at how I'm placing all my napkins and my cutlery
I could tell it wasn't love, I just thought you'd fuck with me
Who could've predicted Lucky Strike would have you stuck with me

[Bridge: Lil Wayne (feat. Drake)]
Yeah, I'm the best rapper alive
Better than all the rest

[Verse 3: Drake]
Everything the same but it feels different
My dad called me up knowing that I still listen
It's been years though, I just learn to deal with it
For real, me and my realtor, we built up a better rapport

[Outro: Drake]
Let's stay together 'til we're ghosts
I want to witness love, I never seen it close
"""
    
    print("Testing Section-Based Filtering")
    print("=" * 50)
    print("Original lyrics with section headers:")
    print(sample_lyrics)
    print("\n" + "=" * 50)
    
    # Extract Drake's sections
    drake_lyrics, stats = extract_artist_sections(sample_lyrics, "Drake")
    
    print("Drake's lyrics only:")
    print(drake_lyrics)
    print("\n" + "=" * 50)
    
    print("Extraction Statistics:")
    print(f"Total sections: {stats['total_sections']}")
    print(f"Drake sections: {stats['artist_sections']}")
    print(f"Other sections: {stats['other_sections']}")
    print(f"\nSections found:")
    for section in stats['sections_found']:
        print(f"  - {section}")
    
    return drake_lyrics, stats

if __name__ == "__main__":
    test_section_filtering() 