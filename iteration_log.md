# Drake vs Kendrick Analysis - Iteration Log

## Project Overview
End-to-end project analyzing the Drake vs Kendrick beef from both macro and micro levels:
- **Macro-level**: Drake corpus vs Kendrick corpus (solo studio albums only)
- **Micro-level**: Diss tracks corpus (from both sides)

## Iteration 1: Basic Setup and Environment Configuration

### Date: [Current Date]
### Goal: Set up basic project structure and Python environment for lyrics collection

### What We Did:

#### 1. Project Structure Setup
- Created basic folder structure:
  - `data/raw/` - For storing scraped lyrics
  - `data/processed/` - For processed data later
  - `src/data_collection/` - For scraping scripts

#### 2. Requirements.txt Creation
- Started with minimal requirements focused on lyrics collection:
  - `lyricsgenius` - For accessing Genius lyrics
  - `pandas` - For data handling
  - `requests` - For API calls
  - `python-dotenv` - For environment variables (API keys)
  - `tqdm` - For progress bars during scraping

#### 3. Python Environment Setup
- Created virtual environment: `python -m venv venv`
- Activated virtual environment
- Fixed package name issue: `lyricgenius` → `lyricsgenius` (correct spelling)
- Successfully installed all packages

### Key Decisions Made:
1. **Minimal Setup Approach**: Focused only on what's needed for lyrics collection initially
2. **Step-by-Step Development**: User wants to build this as a learning project, not auto-generated
3. **Analysis After Collection**: User will decide analysis approach after having the lyrics data

### Current Status:
✅ Virtual environment created and activated
✅ All required packages installed successfully
✅ Basic folder structure in place
✅ Ready for Genius API setup

### Next Steps:
- Set up Genius API access token
- Test basic lyrics collection
- Start building the data collection pipeline

### Technical Notes:
- Used `lyricsgenius` package (not `lyricgenius`)
- Removed version constraints to get latest compatible versions
- All dependencies installed without conflicts

### Files Created/Modified:
- `requirements.txt` - Package dependencies
- `iteration_log.md` - This log file
- Folder structure: `data/`, `src/data_collection/`

---

## Iteration 2: Genius API Setup and Data Collection

### Date: [Current Date]
### Goal: Set up Genius API and collect lyrics from both artists

### What We Did:

#### 1. Genius API Configuration
- Created `.env` file for secure token storage
- Tested API connection successfully
- Fixed timeout issues (5s → 30s timeout)
- Added retry logic for network stability

#### 2. Drake Lyrics Collection
- Created `drake_lyrics_collector.py` with proven structure
- Collected 8 Drake albums:
  - Thank Me Later (2010)
  - Take Care (2011)
  - Nothing Was the Same (2013)
  - If You're Reading This It's Too Late (2014)
  - Views (2016)
  - Scorpion (2018)
  - Certified Lover Boy (2021)
  - For All the Dogs (2023)
- Saved to `data/raw/drake_lyrics_with_headers.csv`

#### 3. Kendrick Lamar Lyrics Collection
- Created `kendrick_lyrics_collector.py` using same structure
- Collected 6 Kendrick albums:
  - Section.80 (2011)
  - good kid, m.A.A.d city (2012)
  - To Pimp a Butterfly (2015)
  - DAMN. (2017)
  - Mr. Morale & the Big Steppers (2022)
  - GNX (2025)
- Saved to `data/raw/kendrick_lyrics_with_headers.csv`

#### 4. Section-Based Filtering
- Created `section_based_filter.py` for precise lyrics filtering
- Designed to extract only main artist verses based on section headers
- Works with both Drake and Kendrick

### Key Decisions Made:
1. **Keep Section Headers**: Preserved `[Verse: Drake]`, `[Chorus: Artist]` headers for precise filtering
2. **Robust Error Handling**: Added retry logic and timeout management
3. **Universal Filter**: Created reusable filter for both artists

### Current Status:
✅ Genius API working with proper timeout handling
✅ Drake lyrics collected (8 albums)
✅ Kendrick lyrics collected (6 albums)
✅ Section-based filter ready for use
✅ Raw data saved with section headers intact

### Technical Notes:
- Fixed `genius._session.timeout` attribute access
- Added 30-second timeouts and 3-retry logic
- Rate limiting with delays between requests
- Cleaned up unnecessary debug scripts

### Files Created/Modified:
- `drake_lyrics_collector.py` - Drake collection script
- `kendrick_lyrics_collector.py` - Kendrick collection script
- `section_based_filter.py` - Universal lyrics filter
- `.env` - API token storage
- `data/raw/drake_lyrics_with_headers.csv` - Drake raw data
- `data/raw/kendrick_lyrics_with_headers.csv` - Kendrick raw data

---

## Iteration 3: Lyrics Cleaning and Preprocessing

### Date: [Current Date]
### Goal: Clean and preprocess lyrics data for analysis

### Lyrics Cleaning and Preprocessing Rules:
```
# Lyrics Cleaning and Preprocessing Rules:
# -----------------------------------------
# 1. Keep only verses, hooks, choruses, and bridges.
#    - Skip intros, outros, interludes, and any section titled "part".
#
# 2. For songs without featured artists:
#    - Sections labeled only as "Verse I" (or similar) with no artist name
#      are assumed to be Drake's verses and should be kept.
#
# 3. For songs with features:
#    - Keep sections where the header contains "Drake" (case-insensitive).
#    - Drop any section header containing an artist name other than Drake.
#    - If a section header contains both Drake and another artist, keep it.
#
# 4. After filtering:
#    - Store cleaned lyrics in lowercase.
#    - Convert to tidy text format: one token (word) per row.
#    - Save output as a cleaned CSV and also as a text corpus.
```

### What We Did:

#### 1. Preprocessing Pipeline Development
- Created `src/preprocessing/lyrics_cleaner.py` for Drake
- Created `src/preprocessing/kendrick_lyrics_cleaner.py` for Kendrick
- Implemented section-based filtering according to established rules
- Added NLTK tokenization with fallback mechanisms

#### 2. Drake Lyrics Preprocessing
- Successfully processed all 8 Drake albums
- Applied section-based filtering rules
- Converted to tidy text format
- Generated cleaned datasets:
  - `data/processed/drake_lyrics_cleaned.csv` - Cleaned lyrics with metadata
  - `data/processed/drake_lyrics_tidy.csv` - Tidy text format (one word per row)

#### 3. Kendrick Lyrics Preprocessing
- Successfully processed all 6 Kendrick albums
- Applied same section-based filtering rules
- Converted to tidy text format
- Generated cleaned datasets:
  - `data/processed/kendrick_lyrics_cleaned.csv` - Cleaned lyrics with metadata
  - `data/processed/kendrick_lyrics_tidy.csv` - Tidy text format (one word per row)

#### 4. Technical Improvements
- Updated `requirements.txt` to include NLTK
- Fixed NLTK data download issues
- Added error handling for tokenization
- Implemented fallback word splitting if NLTK fails

### Key Decisions Made:
1. **Separate Scripts**: Created individual cleaners for each artist for clarity
2. **Section-Based Filtering**: Used precise rules based on Genius section headers
3. **Tidy Text Format**: Converted to one word per row for analysis
4. **Robust Tokenization**: NLTK with fallback for reliability

### Current Status:
✅ Drake lyrics preprocessed and cleaned
✅ Kendrick lyrics preprocessed and cleaned
✅ Tidy text datasets created for both artists
✅ Section-based filtering working correctly
✅ Ready for macro-level analysis

### Technical Notes:
- NLTK punkt and stopwords downloaded successfully
- Fallback tokenization implemented for reliability
- Separate output files for cleaned and tidy formats
- Comprehensive processing statistics generated

### Files Created/Modified:
- `src/preprocessing/lyrics_cleaner.py` - Drake preprocessing script
- `src/preprocessing/kendrick_lyrics_cleaner.py` - Kendrick preprocessing script
- `requirements.txt` - Added NLTK dependency
- `data/processed/drake_lyrics_cleaned.csv` - Drake cleaned data
- `data/processed/drake_lyrics_tidy.csv` - Drake tidy text data
- `data/processed/kendrick_lyrics_cleaned.csv` - Kendrick cleaned data
- `data/processed/kendrick_lyrics_tidy.csv` - Kendrick tidy text data

### Next Steps:
- Begin macro-level analysis using cleaned datasets
- Implement comparative analysis between Drake and Kendrick
- Create visualizations and statistical comparisons
- Prepare for micro-level diss track analysis

---
*This log tracks our iterative development process and key decisions made during the project.* 