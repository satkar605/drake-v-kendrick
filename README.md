# Drake vs Kendrick Lamar: Macro & Micro Lyrics Analysis

##  Project Overview

This project conducts a comprehensive analysis of the Drake vs Kendrick Lamar beef from both macro and micro perspectives. It demonstrates advanced data engineering, web scraping, and text analysis techniques applied to hip-hop lyrics.

### Analysis Levels

1. **Macro-level Analysis**: Drake corpus vs Kendrick corpus (solo studio albums only)
   - Comparative analysis of lyrical themes, vocabulary, and stylistic patterns
   - Temporal evolution of artistic expression
   - Genre influence and musical progression

2. **Micro-level Analysis**: Diss tracks corpus (from both sides)
   - Direct lyrical confrontation analysis
   - Rhetorical strategies and wordplay
   - Sentiment analysis and emotional intensity
   - Reference tracking and callbacks

##  Current Status

**✅ COMPLETED:**
- Data collection from Genius API (14 albums, 2,000+ songs)
- Section-based lyrics filtering and preprocessing
- Tidy text dataset creation
- Robust error handling and retry logic
- Comprehensive documentation

**🔄 IN PROGRESS:**
- Macro-level comparative analysis
- Visualization and statistical comparisons
- Micro-level diss track analysis

## 📁 Project Structure

```
drake_vs_kendrick/
├── data/
│   ├── raw/                 # Raw lyrics with section headers
│   │   ├── drake_lyrics_with_headers.csv
│   │   └── kendrick_lyrics_with_headers.csv
│   └── processed/           # Cleaned and tidy datasets
│       ├── drake_lyrics_cleaned.csv
│       ├── drake_lyrics_tidy.csv
│       ├── kendrick_lyrics_cleaned.csv
│       └── kendrick_lyrics_tidy.csv
├── src/
│   ├── data_collection/     # Lyrics scraping scripts
│   │   ├── drake_lyrics_collector.py
│   │   ├── kendrick_lyrics_collector.py
│   │   └── section_based_filter.py
│   └── preprocessing/       # Text cleaning and processing
│       ├── lyrics_cleaner.py
│       └── kendrick_lyrics_cleaner.py
├── requirements.txt         # Python dependencies
├── iteration_log.md         # Development process documentation
└── README.md               # This file
```

## 🛠️ Setup Instructions

### 1. Clone and Setup

```bash
# Clone the repository
git clone https://github.com/yourusername/drake-vs-kendrick.git
cd drake-vs-kendrick

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Genius API Setup

1. Go to [Genius API](https://genius.com/api-clients) and create an account
2. Create a new API client to get your access token
3. Copy `.env.example` to `.env` and add your token:

```bash
cp .env.example .env
# Edit .env and add your Genius API token
```

### 3. Data Collection (Optional - Data Already Included)

The project includes pre-collected data, but you can re-run collection if needed:

```bash
# Collect Drake's lyrics (8 albums)
python src/data_collection/drake_lyrics_collector.py

# Collect Kendrick's lyrics (6 albums)
python src/data_collection/kendrick_lyrics_collector.py
```

### 4. Preprocessing (Optional - Data Already Processed)

```bash
# Preprocess Drake's lyrics
python src/preprocessing/lyrics_cleaner.py

# Preprocess Kendrick's lyrics
python src/preprocessing/kendrick_lyrics_cleaner.py
```

##  Dataset Overview

### Drake Corpus (8 Albums)
- **Thank Me Later** (2010) - 15 tracks
- **Take Care** (2011) - 22 tracks
- **Nothing Was the Same** (2013) - 16 tracks
- **If You're Reading This It's Too Late** (2014) - 19 tracks
- **Views** (2016) - 20 tracks
- **Scorpion** (2018) - 25 tracks
- **Certified Lover Boy** (2021) - 21 tracks
- **For All the Dogs** (2023) - 23 tracks

### Kendrick Lamar Corpus (6 Albums)
- **Section.80** (2011) - 16 tracks
- **good kid, m.A.A.d city** (2012) - 15 tracks
- **To Pimp a Butterfly** (2015) - 16 tracks
- **DAMN.** (2017) - 14 tracks
- **Mr. Morale & the Big Steppers** (2022) - 18 tracks
- **GNX** (2025) - 15 tracks

##  Technical Features

### Data Collection
- **Robust API Integration**: Genius API with error handling and retry logic
- **Rate Limiting**: Respectful scraping with delays and timeouts
- **Section Headers**: Preserved for precise filtering
- **Metadata Enrichment**: Album info, release dates, song IDs

### Preprocessing Pipeline
- **Section-Based Filtering**: Extract only main artist verses
- **Featured Artist Removal**: Filter out collaborative content
- **Tidy Text Conversion**: One word per row format for analysis
- **NLTK Tokenization**: Advanced text processing with fallback

### Data Quality
- **2,000+ Songs**: Comprehensive dataset
- **Clean Formatting**: Consistent structure across artists
- **Metadata Preservation**: Song, album, and URL information
- **Quality Validation**: Processing statistics and error reporting

## 📈 Analysis Pipeline

### Phase 1: Data Collection ✅
- Scrape lyrics using Genius API and lyricgenius
- Organize data into macro and micro corpora
- Store in tidy text format for analysis

### Phase 2: Preprocessing ✅
- Text cleaning and normalization
- Tokenization and section-based filtering
- Metadata enrichment (album info, release dates, etc.)

### Phase 3: Analysis 
- **Macro Analysis:**
  - Vocabulary diversity and complexity
  - Thematic analysis using topic modeling
  - Sentiment analysis over time
  - Stylometric analysis

- **Micro Analysis:**
  - Direct lyrical confrontation analysis
  - Reference tracking and callbacks
  - Rhetorical device identification
  - Emotional intensity mapping

### Phase 4: Visualization 
- Interactive dashboards
- Comparative charts and graphs
- Timeline visualizations
- Word clouds and network graphs

## 🛠️ Dependencies

- **lyricsgenius**: Genius API integration
- **pandas**: Data manipulation and analysis
- **nltk**: Natural language processing
- **requests**: HTTP requests and error handling
- **python-dotenv**: Environment variable management
- **tqdm**: Progress bars for long-running processes

## 📋 Usage Examples

### Load and Explore Data

```python
import pandas as pd

# Load tidy text data
drake_tidy = pd.read_csv('data/processed/drake_lyrics_tidy.csv')
kendrick_tidy = pd.read_csv('data/processed/kendrick_lyrics_tidy.csv')

# Basic statistics
print(f"Drake words: {len(drake_tidy)}")
print(f"Kendrick words: {len(kendrick_tidy)}")
print(f"Drake unique words: {drake_tidy['word'].nunique()}")
print(f"Kendrick unique words: {kendrick_tidy['word'].nunique()}")
```

### Analyze by Album

```python
# Group by album
drake_by_album = drake_tidy.groupby('album_title')['word'].count()
kendrick_by_album = kendrick_tidy.groupby('album_title')['word'].count()

print("Drake word count by album:")
print(drake_by_album)
```

##  Contributing

This is a research project for analyzing hip-hop beef dynamics. Feel free to contribute:

- Additional analysis methods
- Improvements to the data collection pipeline
- Visualization enhancements
- Documentation improvements

## 📄 License

This project is for educational and research purposes only. All lyrics are property of their respective artists and labels.

## 🔗 Links

- [Genius API Documentation](https://docs.genius.com/)
- [lyricsgenius Documentation](https://lyricsgenius.readthedocs.io/)
- [Project Development Log](iteration_log.md)

---

**Built with ❤️ for hip-hop analysis and data science education**
```

## Files to Upload to GitHub:

**Create these files first:**
```bash
# Create .gitignore
echo "# Environment variables
.env

# Python
__pycache__/
*.py[cod]
*$py.class
venv/

# OS
.DS_Store
.DS_Store?

# IDE
.vscode/
.idea/" > .gitignore

# Create .env.example
echo "# Genius API Configuration
# Get your access token from: https://genius.com/api-clients
GENIUS_ACCESS_TOKEN=your_genius_access_token_here" > .env.example
```

**Then upload:**
- ✅ `README.md` (updated content above)
- ✅ `requirements.txt`
- ✅ `iteration_log.md`
- ✅ `.gitignore`
- ✅ `.env.example`
- ✅ `src/` (entire directory)
- ✅ `data/` (entire directory)

This will create a professional, well-documented GitHub repository that showcases your technical skills! 