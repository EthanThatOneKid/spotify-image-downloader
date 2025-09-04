# Spotify Image Downloader

A Python script that downloads artist profile images and album covers from Spotify for a given artist.

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Set up Spotify API Credentials

1. Go to [Spotify Developer Dashboard](https://developer.spotify.com/dashboard)
2. Create a new app or use an existing one
3. Copy your Client ID and Client Secret

### 3. Set Environment Variables

You have several options to set your Spotify API credentials:

#### Option A: Environment Variables (Recommended)
Set the following environment variables in your system:

```bash
# Windows (Command Prompt)
set SPOTIPY_CLIENT_ID=your_client_id_here
set SPOTIPY_CLIENT_SECRET=your_client_secret_here

# Windows (PowerShell)
$env:SPOTIPY_CLIENT_ID="your_client_id_here"
$env:SPOTIPY_CLIENT_SECRET="your_client_secret_here"

# Linux/Mac
export SPOTIPY_CLIENT_ID=your_client_id_here
export SPOTIPY_CLIENT_SECRET=your_client_secret_here
```

#### Option B: Create a .env file
1. Copy `env.example` to `.env`
2. Replace the placeholder values with your actual credentials

## Usage

Run the script with:

```bash
python spotify_image_downloader.py
```

The script will download images for the artist ID specified in the script (currently set to `7LwsFYi5ugJCKFsXmMVyua`).

### Changing the Artist

To download images for a different artist:

1. Find the artist's Spotify ID from their Spotify URL
2. Edit the `artist_id` variable in `spotify_image_downloader.py`

## Output

Images will be downloaded to the `spotify_images/` directory with the following structure:

```
spotify_images/
└── [Artist Name]/
    ├── artist_profile/
    │   ├── artist_profile_0_640x640.jpg
    │   └── artist_profile_1_320x320.jpg
    └── albums/
        ├── [Album Name]/
        │   ├── album_cover_0_640x640.jpg
        │   └── album_cover_1_300x300.jpg
        └── [Another Album]/
            └── album_cover_0_640x640.jpg
```

## Features

- Downloads all available artist profile images in different sizes
- Downloads all album covers (including singles) in different sizes
- Organizes images in a clean folder structure
- Handles special characters in artist and album names
- Provides download progress and summary

## Requirements

- Python 3.6+
- Spotify API credentials
- Internet connection

## Dependencies

- `spotipy`: Spotify Web API wrapper
- `requests`: HTTP library for downloading images
